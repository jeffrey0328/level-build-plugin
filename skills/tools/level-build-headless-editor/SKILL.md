---
name: level-build-headless-editor
description: >-
  Load before running the game editor without a window: a commandlet, a Python
  script job, a batch export or an asset scan that writes files. Covers the command
  line the project's own tooling uses, how to read the result, what a run that
  writes needs first, and what this skill does not know. Also load when a headless
  run fails to start, or when only its log came back.
---

# Level build: headless editor

Running the editor without a window, so that a batch job is started the way the
project's own tooling starts it and its result is read from the file, not from the
exit code.

## Layers

| Layer | Path |
| --- | --- |
| 1 Index | this file |
| 2 Content | `references/` |
| 3 Cases | `examples/` (index: `examples/case-index.md`) |

## Route

| Task | Read first |
| --- | --- |
| Starting a headless run, or a run failed | `references/usage.md` |
| Improving this skill from observed use | `references/update-loop.md` |
| Editing, renaming or moving a file in `references/` or `examples/`, or a cited `##` heading | `references/cross-reference.md` first |

## Always

- The executable path comes from the plugin's configuration; the command line follows the project's own tooling.
- An exit code of 0 is not a read-back. After a run that changed something, read the changed values back.
- A run that writes a level needs the run folder and the backup copy first, and no open editor may own that level.
- Never write engine API calls from memory: find the project's commandlet or script, or ask.
- The principles skill governs the order of the work, the backup and the evidence; this skill covers only the headless run.
- Experience records: `memory/pitfalls.md` — read its `## Distilled` before the work it covers.
