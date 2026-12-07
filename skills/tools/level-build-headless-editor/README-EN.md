# level-build-headless-editor

[中文](README.md)

The tool skill for running the game editor without a window: a batch job starts the way the project's own tooling starts it, and its result is read from the file rather than from the exit code. It ships inside the level-build-plugin and depends on no other skill.

## Install

Install the plugin that carries it, through the agent app you are running in:

```
Install the plugin "level-build-plugin" into the agent app you are currently running in.
Repo: https://github.com/jeffrey0328/level-build-plugin.git
Steps:
1. First read and follow this agent app's current plugin spec (plugin directory, entry file, how plugins are loaded). Do not edit files until that spec is read.
2. Following that spec, clone this repo into this agent app's plugin directory, using the folder name "level-build-plugin".
3. After the install, run the plugin's doctor tool and confirm whether the engine path exists.
```

## Features

- The standard command line for a headless run: the project file, the commandlet, the common arguments the project already uses, and the log path.
- How a Python script job, an argument file for a very long argument list, and the switch that keeps the editor away from version control are used.
- How to read the result: the exit code says the run finished, the log says what it did, and a changed file is still read back afterwards.
- The four things a run that writes needs first, including that no open editor may write the same level at the same time.
- What this skill does not know: the commandlet and the engine API are the project's own and are never written from memory.

## How to use

Resident: it loads when a conversation turns to a headless editor run, a batch job, a bulk export or an asset scan; no `@` is needed.

| You say | What happens |
| --- | --- |
| "Export the street lamps of this level in a batch" | The doctor runs, the run folder and backup are created, the job starts with the standard command line, and after the process exits the change is read back and recorded |
| "The headless run does not start" | The engine path and the log are checked; no API call is guessed |
| "The exit code is 0, is that success?" | The answer is that an exit code is not evidence and the change still has to be read back |

## Common changes

| What to change | Say to the agent |
| --- | --- |
| The common command-line arguments | "Change the common arguments of a headless run" |
| How the result is read | "Change how a headless run's result is read" |
| The preparation before a writing run | "Change the preparation steps before a headless run that writes" |
| A commandlet that has been confirmed | "Record this headless command: ..." |
