---
name: obsidian-concept-note-expander
description: Expand a concept note into a readable learning note with intuition, How/Why, examples, code or dry run, misconceptions, visual explanation, and wiki relationships. Use when the user asks to make a topic easier to understand or more complete.
---

# Obsidian Concept Note Expander

## Workflow

1. Keep the original file unless the user asks for a new note.
2. Start with a short plain-language explanation before dense terminology.
3. Add the core structure only where missing: intuition, How, Why, practical examples, dry run, trade-offs, common misconceptions, and related notes.
4. If a section becomes too long, summarize and add a subheading. Do not split into a new file unless the note is truly overloaded.
5. Add at least one diagram, image, mermaid block, table, or code trace for every major knowledge point.
6. End with self-check questions when the concept is interview-relevant.

## Quality Bar

- A reader should be able to answer: what it is, why it exists, how it works, when to use it, what can go wrong.
- Prefer concrete implementation logic over abstract prose.
- Keep `How` and `Why` short; move detailed examples into dedicated example sections.

## Useful Local Checks

```powershell
python "<kit-root>/cli/note_workflow_cli.py" images "<note-or-folder>"
python "<kit-root>/cli/note_workflow_cli.py" links "<note-or-folder>" --vault-root "<vault-root>"
```




