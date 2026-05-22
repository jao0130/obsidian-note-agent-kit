"""Obsidian note workflow CLI shared by Codex, Claude Code, and the MCP server.

The tool is intentionally dependency-free. It performs deterministic checks that
should not depend on model judgment: structure, images, wikilinks, inventory, and
basic duplicate detection.
"""

from __future__ import annotations

import argparse
import json
import re
from collections import defaultdict
from pathlib import Path
from typing import Any, Iterable


UNESCAPED_WIKILINK_PIPE_IN_TABLE = re.compile(r"\[\[[^\]]*(?<!\\)\|[^\]]+\]\]")
WIKILINK = re.compile(r"\[\[([^\]]+)\]\]")
IMAGE = re.compile(r"!\[[^\]]*]\([^)]+\)|!\[\[[^\]]+]\]")
MERMAID = "```mermaid"
HEADING = re.compile(r"^(#{1,6})\s+(.+?)\s*$")
SKIP_IMAGE_SECTION_PREFIXES = (
    "參考",
    "資料來源",
    "圖片來源",
    "Wiki",
    "相關筆記",
    "常見追問題",
    "理解檢查",
)


def read_note_text(path: Path) -> str:
    return path.read_text(encoding="utf-8-sig", errors="replace")


def display_path(path: Path, base: Path | None = None) -> str:
    try:
        if base:
            return path.resolve().relative_to(base.resolve()).as_posix()
        return path.resolve().relative_to(Path.cwd().resolve()).as_posix()
    except ValueError:
        return path.as_posix()


def issue(path: Path, severity: str, message: str, line: int | None = None) -> dict[str, Any]:
    payload: dict[str, Any] = {
        "file": path.as_posix(),
        "severity": severity,
        "message": message,
    }
    if line is not None:
        payload["line"] = line
    return payload


def iter_notes(target: Path, include_skills: bool = False) -> list[Path]:
    if target.is_file():
        return [target]

    notes = sorted(
        path
        for path in target.rglob("*.md")
        if "__pycache__" not in path.parts and ".Trash" not in path.parts
    )
    if not include_skills:
        notes = [note for note in notes if note.name != "SKILL.md"]
    return notes


def infer_vault_root(target: Path) -> Path:
    env_root = Path.cwd()
    for candidate in [target.resolve(), *target.resolve().parents]:
        if candidate.name == "Obsidian":
            return candidate
    return env_root.resolve()


def quality_issues(note_path: Path, require_image: bool = False) -> list[dict[str, Any]]:
    text = read_note_text(note_path)
    lines = text.splitlines()
    findings: list[dict[str, Any]] = []

    if "\ufffd" in text:
        findings.append(issue(note_path, "P0", "Contains replacement characters."))
    if "???" in text:
        findings.append(issue(note_path, "P0", "Contains suspicious repeated question marks."))
    if not text.startswith("---"):
        findings.append(issue(note_path, "P2", "Missing YAML frontmatter."))
    if not any(line.startswith("# ") for line in lines):
        findings.append(issue(note_path, "P2", "Missing H1 title."))
    if "## 快速理解" not in text and "## Quick Understanding" not in text:
        findings.append(issue(note_path, "P3", "Missing quick understanding section."))
    if "## Wiki 關係" not in text and "## 相關筆記" not in text:
        findings.append(issue(note_path, "P3", "Missing wiki relationship or related notes section."))
    if require_image and not IMAGE.search(text) and MERMAID not in text:
        findings.append(issue(note_path, "P2", "Missing image or mermaid diagram."))

    findings.extend(table_wikilink_syntax_issues(note_path))

    return findings


def table_wikilink_syntax_issues(note_path: Path) -> list[dict[str, Any]]:
    text = read_note_text(note_path)
    lines = text.splitlines()
    findings: list[dict[str, Any]] = []
    in_fence = False

    for line_number, line in enumerate(lines, start=1):
        if line.strip().startswith("```"):
            in_fence = not in_fence
            continue
        if in_fence:
            continue
        if line.lstrip().startswith("|") and UNESCAPED_WIKILINK_PIPE_IN_TABLE.search(line):
            findings.append(
                issue(
                    note_path,
                    "P1",
                    "Table wikilink alias must escape pipe as \\| to avoid splitting markdown columns.",
                    line_number,
                )
            )

    return findings


def _section_ranges(lines: list[str], heading_level: int) -> list[tuple[int, int, str]]:
    sections: list[tuple[int, int, str]] = []
    starts: list[tuple[int, str]] = []
    in_fence = False

    for index, line in enumerate(lines, start=1):
        if line.strip().startswith("```"):
            in_fence = not in_fence
            continue
        if in_fence:
            continue
        match = HEADING.match(line)
        if not match:
            continue
        level = len(match.group(1))
        if level == heading_level:
            starts.append((index, match.group(2).strip()))

    for offset, (start, title) in enumerate(starts):
        end = starts[offset + 1][0] - 1 if offset + 1 < len(starts) else len(lines)
        sections.append((start, end, title))
    return sections


def image_coverage_issues(note_path: Path, heading_level: int = 2) -> list[dict[str, Any]]:
    text = read_note_text(note_path)
    lines = text.splitlines()
    findings: list[dict[str, Any]] = []

    for start, end, title in _section_ranges(lines, heading_level):
        if title.startswith(SKIP_IMAGE_SECTION_PREFIXES):
            continue
        body = "\n".join(lines[start - 1 : end])
        if not IMAGE.search(body) and MERMAID not in body:
            findings.append(
                issue(
                    note_path,
                    "P2",
                    f"Section lacks image or mermaid diagram: {title}",
                    start,
                )
            )

    return findings


def _split_wikilink_target(raw: str) -> str:
    target = raw.replace("\\|", "|")
    target = target.split("|", 1)[0]
    target = target.split("#", 1)[0]
    return target.strip()


def _candidate_paths(vault_root: Path, link_target: str) -> Iterable[Path]:
    if not link_target or link_target.startswith(("http://", "https://")):
        return []

    normalized = link_target.strip().replace("\\", "/")
    return [
        vault_root / f"{normalized}.md",
        vault_root / normalized,
        vault_root / "OBS" / f"{normalized}.md",
        vault_root / "Templates" / f"{Path(normalized).name}.md",
    ]


def link_issues(note_path: Path, vault_root: Path) -> list[dict[str, Any]]:
    text = read_note_text(note_path)
    findings: list[dict[str, Any]] = []

    for line_number, line in enumerate(text.splitlines(), start=1):
        for raw in WIKILINK.findall(line):
            target = _split_wikilink_target(raw)
            if not target:
                continue
            if not any(candidate.exists() for candidate in _candidate_paths(vault_root, target)):
                findings.append(
                    issue(note_path, "P2", f"Unresolved wikilink target: {target}", line_number)
                )

    return findings


def inventory(notes: list[Path], vault_root: Path) -> dict[str, Any]:
    folders: dict[str, int] = defaultdict(int)
    frontmatter_count = 0
    image_count = 0
    mermaid_count = 0

    for note in notes:
        text = read_note_text(note)
        folders[display_path(note.parent, vault_root)] += 1
        frontmatter_count += int(text.startswith("---"))
        image_count += len(IMAGE.findall(text))
        mermaid_count += text.count(MERMAID)

    return {
        "checked_files": len(notes),
        "frontmatter_files": frontmatter_count,
        "embedded_images": image_count,
        "mermaid_blocks": mermaid_count,
        "folders": dict(sorted(folders.items())),
    }


def duplicate_title_issues(notes: list[Path]) -> list[dict[str, Any]]:
    h1_to_paths: dict[str, list[Path]] = defaultdict(list)
    stem_to_paths: dict[str, list[Path]] = defaultdict(list)

    for note in notes:
        text = read_note_text(note)
        stem_to_paths[note.stem.casefold()].append(note)
        for line in text.splitlines():
            if line.startswith("# "):
                h1_to_paths[line[2:].strip().casefold()].append(note)
                break

    findings: list[dict[str, Any]] = []
    for title, paths in h1_to_paths.items():
        if title and len(paths) > 1:
            joined = ", ".join(path.as_posix() for path in paths)
            findings.append(issue(paths[0], "P3", f"Duplicate H1 title appears in: {joined}"))
    for stem, paths in stem_to_paths.items():
        if stem and len(paths) > 1:
            joined = ", ".join(path.as_posix() for path in paths)
            findings.append(issue(paths[0], "P3", f"Duplicate filename stem appears in: {joined}"))
    return findings


def build_report(
    command: str,
    target: Path,
    *,
    vault_root: Path | None = None,
    require_image: bool = False,
    include_skills: bool = False,
    heading_level: int = 2,
) -> dict[str, Any]:
    target = target.resolve()
    vault_root = (vault_root or infer_vault_root(target)).resolve()
    notes = iter_notes(target, include_skills=include_skills)
    findings: list[dict[str, Any]] = []

    if command in {"quality", "all"}:
        for note in notes:
            findings.extend(quality_issues(note, require_image=require_image))
    if command in {"images", "all"}:
        for note in notes:
            findings.extend(image_coverage_issues(note, heading_level=heading_level))
    if command in {"links", "all"}:
        if command == "links":
            for note in notes:
                findings.extend(table_wikilink_syntax_issues(note))
        for note in notes:
            findings.extend(link_issues(note, vault_root=vault_root))
    if command in {"duplicates", "all"}:
        findings.extend(duplicate_title_issues(notes))

    report: dict[str, Any] = {
        "command": command,
        "target": display_path(target),
        "vault_root": display_path(vault_root),
        "checked_files": len(notes),
        "issue_count": len(findings),
        "issues": findings,
    }
    if command in {"inventory", "all"}:
        report["inventory"] = inventory(notes, vault_root)
    return report


def add_common_arguments(parser: argparse.ArgumentParser) -> None:
    parser.add_argument("target", type=Path, help="Markdown file or directory to scan.")
    parser.add_argument("--vault-root", type=Path, default=None, help="Obsidian vault root.")
    parser.add_argument("--include-skills", action="store_true", help="Include SKILL.md files.")


def main(argv: list[str] | None = None) -> None:
    parser = argparse.ArgumentParser(description="Obsidian note workflow tools.")
    subparsers = parser.add_subparsers(dest="command", required=True)

    for name in ["quality", "images", "links", "duplicates", "inventory", "all"]:
        subparser = subparsers.add_parser(name)
        add_common_arguments(subparser)
        if name in {"quality", "all"}:
            subparser.add_argument("--require-image", action="store_true")
        if name in {"images", "all"}:
            subparser.add_argument("--heading-level", type=int, default=2)

    args = parser.parse_args(argv)
    report = build_report(
        args.command,
        args.target,
        vault_root=args.vault_root,
        require_image=getattr(args, "require_image", False),
        include_skills=args.include_skills,
        heading_level=getattr(args, "heading_level", 2),
    )
    print(json.dumps(report, ensure_ascii=False, indent=2))


if __name__ == "__main__":
    main()

