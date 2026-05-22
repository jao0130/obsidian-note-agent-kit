---
name: obsidian-note-deduplication-editor
description: Remove duplicated or redundant Obsidian note content while preserving the canonical note, existing filenames, wiki links, and reading flow. Use when the user asks to remove repeated content, merge overlap, or keep independent notes responsible for their own topic.
---

# Obsidian Note Deduplication Editor

## Workflow

1. Identify the canonical note for each topic.
2. Keep detailed explanations in the most specific note.
3. Replace repeated content in broader notes with short summaries and wikilinks.
4. Preserve existing filenames and inbound links.
5. Avoid creating a new duplicate note to solve duplication.
6. After edits, check wikilinks and duplicate titles.

## Decision Rules

- If a note is an index, keep only summaries and navigation.
- If a note is a dedicated topic note, keep the detailed explanation there.
- If two notes explain the same thing at the same level, merge into the one with better filename and link coverage.
- If content is interview practice, keep question, expected answer, mistakes, and improvement points together.

## Useful Local Checks

```powershell
python "<kit-root>/cli/note_workflow_cli.py" duplicates "<vault-root>/OBS"
python "<kit-root>/cli/note_workflow_cli.py" links "<vault-root>/OBS" --vault-root "<vault-root>"
```

## Guardrails

- Ask before deleting or moving files.
- Do not rename numbered notes unless the user explicitly wants sequence changes.
- Do not remove examples that are the only practical explanation of a concept.




