from __future__ import annotations

import json
from pathlib import Path


REPO_ROOT = Path(__file__).resolve().parents[1]


def test_plugin_manifest_points_to_public_components() -> None:
    manifest_path = REPO_ROOT / ".codex-plugin" / "plugin.json"

    manifest = json.loads(manifest_path.read_text(encoding="utf-8"))

    assert manifest["name"] == "obsidian-note-agent-kit"
    assert manifest["skills"] == "./skills/"
    assert manifest["mcpServers"] == "./.mcp.json"
    assert (REPO_ROOT / manifest["skills"]).is_dir()
    assert (REPO_ROOT / manifest["mcpServers"]).is_file()


def test_distributable_text_has_no_private_runtime_paths() -> None:
    forbidden_fragments = (
        "." + "agent-tools",
        "." + "obsidian-agent-kit",
        "." + "runtime-venv",
        "iCloudDrive" + "\\" + "iCloud~md" + "~obsidian",
        "iCloud~md" + "~obsidian",
    )
    suffixes = {".md", ".json", ".py", ".ps1", ".toml", ".yaml", ".yml", ".txt"}
    scanned_files = [
        path
        for path in REPO_ROOT.rglob("*")
        if path.is_file()
        and path.suffix.lower() in suffixes
        and path != Path(__file__)
        and ".git" not in path.parts
        and ".venv" not in path.parts
    ]

    leaks = {
        path.relative_to(REPO_ROOT).as_posix(): fragment
        for path in scanned_files
        for fragment in forbidden_fragments
        if fragment in path.read_text(encoding="utf-8", errors="ignore")
    }

    assert leaks == {}
