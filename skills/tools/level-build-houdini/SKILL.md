---
name: level-build-houdini
description: >-
  Load before generating or exporting procedural assets with Houdini for a level:
  building or editing a Houdini project, cooking and exporting FBX, geometry, caches,
  textures or material-layer weight maps, and reading the outputs back in a new
  headless session. Covers picking the version and the driver, keeping the project
  editable, the export steps, and the read-back that proves an export. Also load
  when a Houdini run fails to start or looks unlicensed.
---

# Level build: Houdini

Producing procedural assets for a level with Houdini, and proving each export by
reading it back in a new headless session.

## Layers

| Layer | Path |
| --- | --- |
| 1 Index | this file |
| 2 Content | `references/` |
| 3 Cases | `examples/` (index: `examples/case-index.md`) |

## Route

| Task | Read first |
| --- | --- |
| Create or edit a project, cook its outputs, export FBX, native geometry, caches, textures or material-layer weights | `references/generate-and-export.md` |
| Reload a saved project, read back an export, build previews, report what was verified | `references/verify-outputs.md` |
| Improving this skill from observed use | `references/update-loop.md` |
| Editing, renaming or moving a file in `references/` or `examples/`, or a cited `##` heading | `references/cross-reference.md` first |

## Always

- Run the Houdini version that matches the input project; the executable is the `houdini_hython` value from the plugin's configuration, never a path written into committed text.
- Keep the generation logic and parameters in Houdini nodes and give the delivery branch explicit `OUT_*` nodes, so the delivered project stays editable.
- Every delivered project or export carries a read-back run in a new `hython` process; say which tool the read-back ran in.
- The Houdini read-back proves the file. What entered the level is proved by the level's own read-back.
- The principles skill governs the order of the work, the backup and the evidence; this skill covers only Houdini.
- Experience records: `memory/pitfalls.md` — read its `## Distilled` before the work it covers.
