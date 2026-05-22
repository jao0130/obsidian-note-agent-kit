from __future__ import annotations

import importlib.util
from pathlib import Path

import pytest


SAMPLE_VAULT = Path(__file__).resolve().parents[1] / "examples" / "sample-vault"
SERVER_PATH = Path(__file__).resolve().parents[1] / "mcp" / "note_vault_server.py"


@pytest.fixture()
def server_module(monkeypatch: pytest.MonkeyPatch):
    monkeypatch.setenv("OBSIDIAN_VAULT_ROOT", str(SAMPLE_VAULT))
    spec = importlib.util.spec_from_file_location("note_vault_server_for_tests", SERVER_PATH)
    assert spec is not None
    assert spec.loader is not None
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


def test_search_notes_reads_only_allowlisted_sample_vault(server_module) -> None:
    results = server_module.search_notes("quick understanding")

    assert [result["path"] for result in results] == ["OBS/Valid_Knowledge_Note.md"]


def test_note_resource_rejects_path_traversal(server_module) -> None:
    with pytest.raises(ValueError, match="outside"):
        server_module._safe_markdown_path("../README.md")
