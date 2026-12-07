# Verification: proving a level change on the real level

**How to read:** § What counts as proof for any change; § The read-back file for the record a run leaves; § Evidence for what a hand-over carries; § A check proves itself first before a new check is trusted.

| Need | Section |
| --- | --- |
| What counts as proof | § What counts as proof |
| What a run records | § The read-back file |
| What a hand-over carries | § Evidence |
| Trusting a new check | § A check proves itself first |

## What counts as proof

A level file is binary, so a diff shows nothing. Proof is a **read-back of the real thing**, taken after the change by a tool, from the file that was changed: which actors exist, their transforms, their counts, the assets they reference, and the values the change was about. Where the look matters, proof also carries an image rendered from the level.

None of these is proof: a job that exited with code 0, a log line that says a save happened, the agent's own report that it did the thing.

## The read-back file

Every run that changes something writes `readback.json` into its run folder, and the check tool reads it:

```json
{
  "target": "Content/Maps/Plaza.umap",
  "asset": "/Game/Maps/Plaza",
  "written_by": "headless-editor",
  "read_back_by": "headless-editor",
  "backup": "backup/Plaza.umap",
  "items": [
    { "what": "street lamp actors", "expected": 12, "actual": 12 },
    { "what": "lamp height in cm", "expected": 420, "actual": 420 }
  ]
}
```

| Field | Meaning |
| --- | --- |
| `target` | the changed file, relative to the project root |
| `asset` | the engine-side asset path, when the target is a level or an asset |
| `written_by` | the tool that made the change |
| `read_back_by` | the tool that read the values back; the same tool is allowed, another one is stronger |
| `backup` | the copy taken before the first write, relative to the run folder; required when `target` already existed |
| `items` | one entry per value read back: what was read, what the change intended, what the file holds now |

An item whose `expected` and `actual` differ is a failed step, not a note: the run stops there.

## Evidence

Every hand-over carries:

- what changed, in the level's own terms;
- which tool made each change and which tool read it back;
- the report the check tool wrote, and where the run folder is;
- what was **not** checked, and what a person still has to judge.

Evidence lives under the project's `Saved/LevelBuild/<run>/` folder, which the project's ignore file keeps out of version control and out of packaging. A review reads the evidence, not the agent's summary of it.

## A check proves itself first

A new check is trusted only after it has failed on a real violation. The check tool runs every check against its own broken sample (`selftest`); a check that does not fail on its sample is not a check yet. A check that cannot settle a property says so in its report instead of passing quietly.
