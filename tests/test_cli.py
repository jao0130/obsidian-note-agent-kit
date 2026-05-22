from __future__ import annotations

from pathlib import Path

from cli.note_workflow_cli import build_report


SAMPLE_VAULT = Path(__file__).resolve().parents[1] / "examples" / "sample-vault"


def test_link_report_finds_broken_wikilinks_and_table_pipes() -> None:
    report = build_report("links", SAMPLE_VAULT / "OBS", vault_root=SAMPLE_VAULT)

    messages = [issue["message"] for issue in report["issues"]]

    assert any("Unresolved wikilink" in message for message in messages)
    assert any("Table wikilink alias must escape pipe" in message for message in messages)


def test_inventory_counts_sample_markdown_notes() -> None:
    report = build_report("inventory", SAMPLE_VAULT / "OBS", vault_root=SAMPLE_VAULT)

    assert report["checked_files"] == 4
    assert report["inventory"]["checked_files"] == 4
