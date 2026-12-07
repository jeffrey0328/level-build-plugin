---
name: level-build-principles
description: >-
  Load before any level or scene work in a game project, and before reporting that
  a scene change is done: placing, moving or editing actors, terrain, foliage,
  lighting, collision or navigation; touching a level file; running a headless
  editor job that writes assets. Covers the order of the work, proving a change on
  the real level, making a level change reversible, when to stop and ask, and what
  enforces each rule. Also load when asked what the level building rules are, or
  why a scene change was rejected.
---

# Level build principles

How level work is done so that a change can be trusted: the order of the work, the
evidence that proves it, and the points where the agent stops instead of guessing.

## Layers

| Layer | Path |
| --- | --- |
| 1 Index | this file |
| 2 Content | `references/` |
| 3 Cases | `examples/` (index: `examples/case-index.md`) |

## Route

| Task | Read first |
| --- | --- |
| Starting level work, or unsure what comes first | `references/workflow.md` |
| About to change a level file, or a change is not obviously undoable | `references/reversibility.md` |
| About to report a level change, or a review is starting | `references/verification.md` |
| The user corrected a level change, or a check is being added | `references/corrections.md` |
| A decision is not settled by the task or by a written standard | `references/judgment.md` |
| Checking what enforces a rule, or adding a rule | `references/enforcement-table.md` |
| Looking for the project's own scene standards | `references/scene-standards.md` |
| Improving this skill from observed use | `references/update-loop.md` |
| Editing, renaming or moving a file in `references/` or `examples/`, or a cited `##` heading | `references/cross-reference.md` first |

## Always

- Run the plugin's doctor tool before the first level change of a session: it reports which tools are usable and refreshes the registered skills.
- A level file is binary, so a diff is not evidence. Every change is proved by a read-back of the real file (`references/verification.md`).
- Nothing is submitted to version control by a run. Submission is the user's decision after acceptance.
- An unwritten standard is a question, not a decision: stop and ask (`references/judgment.md`).
- Experience records: `memory/pitfalls.md` — read its `## Distilled` before the work it covers.
