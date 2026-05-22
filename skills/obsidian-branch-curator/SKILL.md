---
name: obsidian-branch-curator
description: Curate a whole Obsidian note branch through inventory, P0-P4 issue classification, bounded patching, validation, and summary. Use when the user asks to process a category such as ML, system design, web backend, AI tools, embedded, or algorithms across multiple notes.
---

# Obsidian Branch Curator

## Workflow

1. Define the branch path and scope before editing.
2. Inventory notes and classify issues:
   - `P0`: broken markdown, corrupted text, wrong facts
   - `P1`: misleading or missing core knowledge
   - `P2`: missing examples, visuals, dry runs, links
   - `P3`: readability, repeated How/Why, long sections
   - `P4`: polish and formatting
3. Propose a bounded patch plan when the branch is large.
4. Process in rounds. Do not edit too many files at once.
5. Prefer in-place edits and preserve filenames.
6. Validate with CLI after each meaningful batch.
7. Summarize changed files, issue classes fixed, and remaining backlog.

## Useful Local Checks

```powershell
python "<kit-root>/cli/note_workflow_cli.py" all "<branch-path>" --vault-root "<vault-root>"
```

If the `note-vault` MCP server is available, use `inventory_notes`, `branch_quality_report`, `link_report`, and `search_notes` before editing.

## Guardrails

- Ask before deleting, moving, or renaming files.
- Do not create a second replacement note when the existing note can be improved.
- Respect the user's rule: avoid over-fragmentation and keep original filenames when possible.




