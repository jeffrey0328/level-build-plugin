# Working in the running editor through the bridge

**How to read:** § Before the first change for the setup; § One change, one read-back for the loop; § What the bridge cannot tell you for the limits; § The tool map for where the mapping lives.

| Need | Section |
| --- | --- |
| Starting | § Before the first change |
| The loop | § One change, one read-back |
| Limits | § What the bridge cannot tell you |
| Which tool does what | § The tool map |

## Before the first change

1. Run the plugin's doctor tool. It reports the project root, which configuration layer supplied each value, and whether the bridge answers.
2. A bridge that does not answer is a stopped run: the editor is not running, or it runs without the bridge. Do not fall back to writing the level file directly; report it and let the user start the editor.
3. Read the tools the bridge advertises in this session. Their names and arguments come from the bridge, not from this skill and not from memory.
4. Create the run folder and the backup copy (the reversibility reference of the principles skill).

## One change, one read-back

- Map the step to one advertised tool. A step that needs a capability no advertised tool has stops the run: say what is missing.
- Make one change, then read the changed values back through the bridge. The read-back is a separate call that reads the level's current state, not the reply of the write call.
- Record each read-back in the run's `readback.json` (the verification reference of the principles skill).
- Steps that write the same level run in sequence.

## What the bridge cannot tell you

- A success reply is not a read-back.
- A picture of the editor window is not the level's state.
- The advertised tool list changes with the editor and the bridge version. When a call fails with an unknown tool or an unknown argument, read the advertised list again instead of guessing.

## The tool map

`references/tool-map.md` holds the mapping this project has confirmed: which bridge tool does what, and what it can read back. It ships empty; a row is added from a real run, never from assumption.
