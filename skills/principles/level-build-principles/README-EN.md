# level-build-principles

[中文](README.md)

The principles that are loaded before any level work: the order of the work, how a change is proved on the real level, how a change stays reversible, and when the agent must stop and ask. It ships inside the level-build-plugin and depends on no other skill, rule or project instruction file.

## Install

Install the plugin that carries it, through the agent app you are running in:

```
Install the plugin "level-build-plugin" into the agent app you are currently running in.
Repo: https://github.com/jeffrey0328/level-build-plugin.git
Steps:
1. First read and follow this agent app's current plugin spec (plugin directory, entry file, how plugins are loaded). Do not edit files until that spec is read.
2. Following that spec, clone this repo into this agent app's plugin directory, using the folder name "level-build-plugin".
3. After the install, run the plugin's doctor tool and confirm it reports the project root and the configuration keys.
```

## Features

- A fixed order for level work: align the requirements, settle the decisions, split into steps, execute one at a time, check, hand over for acceptance.
- Every change is proved by a read-back of the real file, and the hand-over states which evidence it carries.
- A run folder and a backup copy before the first write, plus the read-only and checkout rules of the version-control system.
- The situations where the agent must stop and ask, and how it asks.
- A table that names what enforces each principle.
- A slot for the project's own scene standards: an unregistered standard counts as unwritten, and every report says it was not covered.

## How to use

Resident: it loads when a conversation turns to building or editing a level, placing or changing scene elements; no `@` is needed. `/level-build` starts from it as well.

| You say | What happens |
| --- | --- |
| "Add a row of street lamps to the level" | The principles load first, the requirements and decisions are settled, then the steps run with a read-back |
| "Is the scene change done?" | The read-back record and the check report are shown, and what was not checked is named |
| "Why was this change rejected?" | The reason is given against the principle table and the check that enforces it |
| "What is our naming standard?" | The standards slot is pointed at; when nothing is registered, the answer is that it is not written |

## Common changes

| What to change | Say to the agent |
| --- | --- |
| The stages or their order | "Change the stages of the level workflow" |
| The evidence a hand-over carries | "Change the evidence a hand-over must carry" |
| The backup requirements before a write | "Change the backup requirements before a write to ..." |
| When the agent must stop and ask | "Change the situations where the agent must stop and ask" |
| The project's own scene standards | "Register this scene standard: ..." |
| What enforces a principle | "Change this row of the enforcement table to be enforced by a check" |
