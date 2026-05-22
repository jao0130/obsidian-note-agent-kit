"""Read-only MCP server for an Obsidian note vault.

Install the official MCP Python SDK before running:

    pip install "mcp[cli]"
    python note_vault_server.py

The server exposes read-only tools/resources first. Add write tools only after
you have approval gates, backups, and validation in place.
"""

from __future__ import annotations

import os
import sys
from pathlib import Path
from typing import Any

from mcp.server.fastmcp import FastMCP

CLI_DIR = Path(__file__).resolve().parents[1] / "cli"
sys.path.insert(0, str(CLI_DIR))

from note_workflow_cli import build_report, image_coverage_issues, iter_notes, quality_issues


DEFAULT_VAULT_ROOT = Path.cwd()
VAULT_ROOT = Path(os.environ.get("OBSIDIAN_VAULT_ROOT", DEFAULT_VAULT_ROOT)).resolve()
MAX_READ_CHARS = 20_000

mcp = FastMCP("note-vault", json_response=True)


def _safe_markdown_path(relative_path: str) -> Path:
    candidate = (VAULT_ROOT / relative_path).resolve()
    if VAULT_ROOT not in candidate.parents and candidate != VAULT_ROOT:
        raise ValueError("Path is outside the allowlisted vault root.")
    if candidate.suffix.lower() != ".md":
        raise ValueError("Only markdown notes can be read.")
    if not candidate.exists():
        raise FileNotFoundError(relative_path)
    return candidate


@mcp.tool()
def search_notes(query: str, limit: int = 20) -> list[dict[str, Any]]:
    """Search markdown notes by case-insensitive keyword."""
    normalized_query = query.casefold()
    results: list[dict[str, Any]] = []

    for note_path in iter_notes(VAULT_ROOT, include_skills=False):
        text = note_path.read_text(encoding="utf-8-sig", errors="replace")
        if normalized_query not in text.casefold():
            continue

        relative_path = note_path.relative_to(VAULT_ROOT).as_posix()
        first_match = next(
            (line.strip() for line in text.splitlines() if normalized_query in line.casefold()),
            "",
        )
        results.append({"path": relative_path, "match": first_match[:240]})
        if len(results) >= limit:
            break

    return results


@mcp.resource("note://{relative_path}")
def read_note(relative_path: str) -> str:
    """Read one markdown note from the allowlisted vault root."""
    note_path = _safe_markdown_path(relative_path)
    return note_path.read_text(encoding="utf-8-sig", errors="replace")[:MAX_READ_CHARS]


@mcp.tool()
def quality_report(relative_path: str, require_image: bool = False) -> dict[str, Any]:
    """Return a lightweight quality report for one markdown note."""
    note_path = _safe_markdown_path(relative_path)
    text = note_path.read_text(encoding="utf-8-sig", errors="replace")

    return {
        "path": note_path.relative_to(VAULT_ROOT).as_posix(),
        "has_frontmatter": text.startswith("---"),
        "has_h1": any(line.startswith("# ") for line in text.splitlines()),
        "has_quick_understanding": "## 快速理解" in text,
        "has_wiki_relationships": "## Wiki 關係" in text,
        "image_count": text.count("!["),
        "mermaid_count": text.count("```mermaid"),
        "replacement_characters": text.count("\ufffd"),
        "issues": quality_issues(note_path, require_image=require_image),
    }


@mcp.tool()
def branch_quality_report(folder: str = "OBS", require_image: bool = False) -> dict[str, Any]:
    """Run deterministic quality checks for a folder or markdown note."""
    target = (VAULT_ROOT / folder).resolve()
    return build_report("quality", target, vault_root=VAULT_ROOT, require_image=require_image)


@mcp.tool()
def image_coverage_report(relative_path: str, heading_level: int = 2) -> dict[str, Any]:
    """Check whether each major heading has an image or mermaid diagram."""
    note_path = _safe_markdown_path(relative_path)
    return {
        "path": note_path.relative_to(VAULT_ROOT).as_posix(),
        "issues": image_coverage_issues(note_path, heading_level=heading_level),
    }


@mcp.tool()
def link_report(folder: str = "OBS") -> dict[str, Any]:
    """Check unresolved Obsidian wikilinks under a folder or note."""
    target = (VAULT_ROOT / folder).resolve()
    return build_report("links", target, vault_root=VAULT_ROOT)


@mcp.tool()
def inventory_notes(folder: str = "OBS") -> dict[str, Any]:
    """Return note counts, image counts, mermaid counts, and folder distribution."""
    target = (VAULT_ROOT / folder).resolve()
    return build_report("inventory", target, vault_root=VAULT_ROOT)


@mcp.prompt()
def note_review_prompt(note_type: str = "knowledge") -> str:
    """Return a review prompt for an Obsidian note type."""
    return (
        f"Review this {note_type} Obsidian note for correctness, readability, "
        "examples, diagrams, dry runs, duplicate content, and wiki links. "
        "Prefer in-place edits and preserve filenames."
    )


if __name__ == "__main__":
    mcp.run(transport=os.environ.get("NOTE_VAULT_MCP_TRANSPORT", "stdio"))

