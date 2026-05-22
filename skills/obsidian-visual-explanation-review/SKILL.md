---
name: obsidian-visual-explanation-review
description: Ensure each major knowledge point in Obsidian notes has a visual aid, such as an image, mermaid diagram, table, code trace, dry run, or arrows-plus-text explanation. Use when the user says images are too few or text is hard to read.
---

# Obsidian Visual Explanation Review

## Workflow

1. Identify major `##` knowledge sections and concept clusters.
2. For each section, check whether the existing visual actually explains the concept, not just decorates the note.
3. Prefer stable external images with source links when the user asks for external references.
4. Use mermaid or text-arrow diagrams for local process explanations, code dry runs, and workflow logic.
5. Keep flowcharts and knowledge diagrams separate when both are useful.
6. Place source links near external images or in a source table.

## Visual Types

| Need | Good visual |
|---|---|
| Process | Mermaid flowchart |
| Algorithm path | arrows plus numbered states |
| Model architecture | external architecture diagram |
| Data pipeline | staged boxes with inputs and outputs |
| Code behavior | dry-run table |
| Trade-off | comparison table |

## Useful Local Checks

```powershell
python "<kit-root>/cli/note_workflow_cli.py" images "<note-or-folder>" --heading-level 2
```

## Guardrails

- Do not use images without recording a source URL.
- Do not let labels overlap arrows in diagrams; put text beside the arrow or inside clear nodes.
- Do not replace useful flowcharts; add knowledge diagrams alongside them.




