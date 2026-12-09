# level-build-editor-bridge

[中文](README.md)

The tool skill for changing a level in a running game editor: every change goes through the bridge and is read back from the level itself. It ships inside the level-build-plugin and depends on no other skill.

## Install

Install the plugin that carries it, through the agent app you are running in:

```
Install the plugin "level-build-plugin" into the agent app you are currently running in.
Repo: https://github.com/jeffrey0328/level-build-plugin.git
Steps:
1. First read and follow this agent app's current plugin spec (plugin directory, entry file, how plugins are loaded). Do not edit files until that spec is read.
2. Following that spec, clone this repo into this agent app's plugin directory, using the folder name "level-build-plugin".
3. After the install, run the plugin's doctor tool and confirm whether the bridge answers.
```

## Features

- An environment check before the first change: project root, which configuration layer supplied each value, and whether the bridge answers.
- The loop of one change and one read-back: after a write, a separate call reads the level's current state.
- A plain list of what is not evidence: a success reply and a picture of the editor window are not the level's state.
- Tool names and arguments come only from what the bridge advertises in the session, never from memory.
- A slot for the tool map: which bridge tool does what and what it can read back, filled from real runs only.
- When the bridge answers from the wrong project: find which editor owns the port, guide a port change in project settings, and reconnect to the right editor.
- Full size of a world-partition landscape: enumerate every proxy descriptor (unloaded ones included) to compute the full heightmap resolution, not the loaded window.

## How to use

Resident: it loads when a conversation turns to changing a level in the running editor, placing or editing scene elements; no `@` is needed.

| You say | What happens |
| --- | --- |
| "Place street lamps along both sides of the plaza in the editor" | The doctor runs first, the advertised tools are read, each change is read back, and the evidence is handed over |
| "The bridge does not connect" | The doctor result is reported; the level file is never written directly to work around it |
| "What does this bridge tool do?" | The tool map is consulted; when nothing is recorded, the answer is that it was never confirmed |
| "The bridge connects but the project is wrong" | The editor owning the port is identified, a port change in project settings is guided, and the project is re-verified after reconnecting |
| "How big is the landscape, what size heightmap to export?" | Every landscape proxy descriptor is enumerated to compute the full resolution and the export size |

## Common changes

| What to change | Say to the agent |
| --- | --- |
| The checks before the first change | "Change the checks before the first bridge change" |
| The read-back requirements | "Change the bridge read-back requirements" |
| The tool map | "Record this bridge tool: ..." |
| What does not count as evidence | "Add one more thing that is not evidence" |
