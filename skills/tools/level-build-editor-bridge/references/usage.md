# Working in the running editor through the bridge

**How to read:** § Before the first change for the setup; § One change, one read-back for the loop; § What the bridge cannot tell you for the limits; § The tool map for where the mapping lives.

| Need | Section |
| --- | --- |
| Starting | § Before the first change |
| The loop | § One change, one read-back |
| Wrong project or a dead port | § When the bridge answers from the wrong editor |
| Full size of a world-partition landscape | § Measuring a world-partition landscape's full size |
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

## When the bridge answers from the wrong editor

More than one editor can run on a machine, and the bridge reaches whichever one
owns the remote-control port. A read that looks plausible can still come from
another project.

1. Compare the project and level in `editor_state` with the session's project.
   A mismatch stops the run: nothing read so far is evidence about this level.
2. List the running editor processes and find the one that has the session's
   project open.
3. Read that project's editor log for the remote-control HTTP bind failure: the
   first editor binds the default port, a later one logs the failure and serves
   no HTTP at all.
4. Ask the user to change the remote-control HTTP port in the editor's project
   settings (the setting lives there, not in editor preferences). Changing it
   restarts the HTTP server on the new port without an editor restart.
5. Talk to the new port directly over the remote-control HTTP API and confirm
   the project again before any read or change.

## Measuring a world-partition landscape's full size

Loaded landscape actors are only the window around the editor camera; the full
landscape is larger. Landscape info objects and heightmap textures are not
exposed to Python or to remote property reads.

1. List the loaded streaming proxies; derive quads per proxy from the grid
   spacing divided by the actor scale.
2. Enumerate every actor descriptor through the world-partition blueprint
   library's no-argument descriptor getter; it includes unloaded actors.
3. Keep the descriptors whose native class is the landscape streaming proxy
   class and union their bounds; that union is the full landscape extent.
4. Cross-check: proxy names carry grid indices, and index times spacing plus
   the origin must match the loaded positions; the union size must equal the
   grid count times the spacing.
5. Report vertices = quads + 1 per axis; that is the heightmap resolution to
   export from the DCC tool.

## What the bridge cannot tell you

- A success reply is not a read-back.
- A picture of the editor window is not the level's state.
- The advertised tool list changes with the editor and the bridge version. When a call fails with an unknown tool or an unknown argument, read the advertised list again instead of guessing.

## The tool map

`references/tool-map.md` holds the mapping this project has confirmed: which bridge tool does what, and what it can read back. It ships empty; a row is added from a real run, never from assumption.
