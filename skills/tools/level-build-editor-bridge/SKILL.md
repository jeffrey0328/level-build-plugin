---
name: level-build-editor-bridge
description: >-
  Load before changing a level in a running game editor through the editor bridge:
  placing, moving or deleting actors, editing properties, or reading the level's
  current state while the editor is open. Covers the setup check, the loop of one
  change and one read-back, what a bridge reply does not prove, and the tool map
  that records which bridge tool does what. Also load when a bridge call fails
  with an unknown tool or argument.
---

# Level build: editor bridge

Working in the running editor through the bridge, so that every change is read back
from the level itself.

## Layers

| Layer | Path |
| --- | --- |
| 1 Index | this file |
| 2 Content | `references/` |
| 3 Cases | `examples/` (index: `examples/case-index.md`) |

## Route

| Task | Read first |
| --- | --- |
| Starting work in the editor, or a bridge call failed | `references/usage.md` |
| Finding out which bridge tool does what | `references/tool-map.md` |
| Improving this skill from observed use | `references/update-loop.md` |
| Editing, renaming or moving a file in `references/` or `examples/`, or a cited `##` heading | `references/cross-reference.md` first |

## Always

- The bridge's tool names and arguments come from what the bridge advertises in this session. Never call a tool from memory.
- A reply that says a call succeeded is not a read-back. Read the changed values back through a separate call.
- The open editor owns the level it has open. A headless job does not write the same level in the same run.
- The principles skill governs the order of the work, the backup and the evidence; this skill covers only the bridge.
- Experience records: `memory/pitfalls.md` — read its `## Distilled` before the work it covers.
