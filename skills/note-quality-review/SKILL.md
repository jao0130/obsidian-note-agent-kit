---
name: note-quality-review
description: Use when reviewing Obsidian markdown notes for structure, readability, diagrams, examples, dry runs, wiki links, duplicate content, and note workflow consistency.
---

# Note Quality Review

## Goal

Review and improve an existing Obsidian note without creating duplicate notes or breaking existing wiki links.

## Workflow

1. Identify the note type: knowledge note, index, exercise, project blueprint, interview note, or source synthesis.
2. Check required structure: frontmatter, title, abstract, quick understanding, examples, diagrams, dry run, trade-offs, common misconceptions, wiki links.
3. Classify issues:
   - `P0`: broken markdown, corrupted text, wrong facts, invalid links that block reading.
   - `P1`: misleading explanation, missing core prerequisite, missing required image for a major knowledge point.
   - `P2`: incomplete examples, missing dry run, weak practical interpretation.
   - `P3`: readability, duplicated How / Why wording, section too long.
   - `P4`: polish, wording, table cleanup, link label quality.
4. Prefer in-place edits over new notes.
5. Preserve existing filenames unless the user explicitly asks to rename.
6. When adding images, prefer stable source pages and record source links near the image or in a source table.
7. Validate with a lightweight markdown/link/image coverage check before claiming completion.

## Output

Return:

- changed files
- issue classes fixed
- remaining gaps
- validation performed

## Guardrails

- Do not delete or move notes without explicit approval.
- Do not create a replacement note when the existing note can be improved.
- Do not break Obsidian wikilink syntax.
- Do not hide uncertainty when a source or image is unstable.


