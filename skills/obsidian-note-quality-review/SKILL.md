---
name: obsidian-note-quality-review
description: Review and improve an existing Obsidian markdown note for correctness, structure, readability, diagrams, examples, dry runs, and wiki links. Use when the user asks to check, strengthen, audit, or polish a note without creating duplicate files.
---

# Obsidian Note Quality Review

## Workflow

1. Identify the note type: index, knowledge note, exercise, project blueprint, interview note, or source synthesis.
2. Inspect required structure: frontmatter, H1, abstract, quick understanding, practical examples, diagrams, dry run, trade-offs, misconceptions, and wiki relationships.
3. Classify issues as `P0` broken/corrupted, `P1` wrong or misleading, `P2` incomplete, `P3` readability, `P4` polish.
4. Prefer editing the existing file in place. Do not create a replacement note unless the user explicitly asks.
5. Preserve filenames and Obsidian wikilinks.
6. Check Markdown table wikilinks: alias pipes inside tables must be written as `\|`, not raw `|`.
7. Validate before final response.

## Useful Local Checks

Use the CLI when deterministic checks help:

```powershell
python "<kit-root>/cli/note_workflow_cli.py" quality "<vault-root>/OBS/machine-learning" --require-image
python "<kit-root>/cli/note_workflow_cli.py" links "<vault-root>/OBS/embedded-dev" --vault-root "<vault-root>"
python "<kit-root>/cli/note_workflow_cli.py" all "<vault-root>/OBS/ai-tools" --vault-root "<vault-root>"
```

The `links` command checks unresolved wikilinks and table-safe wikilink aliases, especially raw `|` inside markdown tables.

If the `note-vault` MCP server is available, use it for read-only search, note reads, quality reports, image coverage reports, link reports, and inventory.

## Guardrails

- Do not delete, move, or rename notes without explicit approval.
- Do not break table-safe wikilinks; use `\|` inside markdown tables.
- Do not add unsupported claims without source links.
- Keep final summaries focused on changed files, fixed issue classes, validation, and remaining gaps.




