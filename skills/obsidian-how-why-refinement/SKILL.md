---
name: obsidian-how-why-refinement
description: Refine repetitive How and Why sections in Obsidian notes into concise, useful explanations. Use when the user says How/Why wording is repetitive, too generic, too stiff, or hard to read.
---

# Obsidian How / Why Refinement

## Workflow

1. Read the surrounding section before editing `How` or `Why`.
2. Remove generic filler like "先看模型、工具、狀態..." unless it is truly specific to the topic.
3. Make `How` explain mechanism: inputs, operations, state changes, outputs.
4. Make `Why` explain design pressure: what problem this solves, what trade-off it accepts.
5. Move examples, caveats, and dry runs into separate subsections if they make `How` or `Why` too long.
6. Keep the note in the user's Traditional Chinese style.

## Target Shape

```markdown
### How

- Step 1 with concrete input/output.
- Step 2 with what changes internally.
- Step 3 with final result or decision.

### Why

- Problem this design solves.
- Trade-off it accepts.
- When it is not the right tool.
```

## Guardrails

- Do not make every note sound identical.
- Do not delete important caveats; move them to a better place.
- Do not turn technical mechanism into motivational prose.


