# Reversibility: being able to undo a level change

**How to read:** § Before the first write for what a run sets up; § During the run for keeping steps undoable; § Rollback for what a hand-over states.

| Need | Section |
| --- | --- |
| Setting up a run | § Before the first write |
| Keeping steps undoable | § During the run |
| What the hand-over states | § Rollback |

## Before the first write

1. **Create the run folder** `Saved/LevelBuild/<run>/` in the project. Everything the run produces goes there: the backup, the read-back, the images, the check report.
2. **Know the version-control state.** In a Perforce workspace a file is read-only until it is checked out; the project's own tooling checks a file out (`p4 edit`) before it overwrites or deletes it. A level that is not checked out cannot be saved — treat a failed save as "nothing changed", and never force the write.
3. **Copy the file** the run is about to change into `backup/` inside the run folder, before the first write, and record it as `backup` in `readback.json`. A binary level has no merge and no diff: the copy is the only way back.
4. **Know who owns the file.** Two writers on one level lose a write. If an editor session already has the level open, work through that session or stop.

## During the run

- One change, one read-back, then the next step. A step that fails is restored before anything else is attempted.
- Prefer adding over rewriting: an added actor is undone by deleting it; a rewritten actor is undone only from the copy.
- Never submit. Submission to version control is the user's decision after acceptance; a run that submits cannot be undone by the run.

## Rollback

Every hand-over states, in one line, what restores the state before the run: which copy to put back, which files to return to their depot state (`p4 revert`), and what was added that has no depot version. If no such line can be written, the run is not finished.
