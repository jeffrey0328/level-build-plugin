# level-build-plugin

[中文](README.md)

A plugin that makes AI-built game scenes trustworthy: the principles for level work, the usage of each tool, the check scripts, and the tools that run them, all in one package. Once it is installed, no other skill, rule file or project instruction file is needed: level work has a fixed order, evidence it must leave, and checks that catch what was skipped.

## Install

Install it through the agent app you are running in:

```
Install the plugin "level-build-plugin" into the agent app you are currently running in.
Repo: https://github.com/jeffrey0328/level-build-plugin.git
Steps:
1. First read and follow this agent app's current plugin spec (plugin directory, entry file, how plugins are loaded). Do not edit files until that spec is read.
2. Following that spec, clone this repo into this agent app's plugin directory, using the folder name "level-build-plugin". A directory under the global plugins folder is discovered automatically; anywhere else needs one plugin entry in the configuration, as that spec says.
3. After the install, run the plugin's doctor tool and confirm it reports the project root and the configuration keys.
```

## Features

- The plugin registers its own bundled skills: one plugin entry is the whole installation, with no separate skills source.
- The principles skill: the order of level work, evidence on the real level, reversibility before a write, when to stop and ask, and what enforces each rule.
- Tool skills by function: editor bridge, headless editor, Houdini; the project's own scene standards are a slot the user registers.
- Two tools: an environment doctor (project root, configuration layers, bridge, engine, Python, version control) and the check runner (the report goes into the project's run folder).
- Three commands: `/level-build`, `/level-build-doctor`, `/level-build-check`.
- Six checks, each with a deliberately broken sample; the self-test proves they really fail.

## How to use

Resident: when a conversation turns to building or editing a level, the bundled skills load by situation; no `@` is needed. The commands start the work directly.

| You say | What happens |
| --- | --- |
| `/level-build` | The principles and the matching tool skill load, and the requirements are aligned first |
| `/level-build-doctor` | The doctor reports the state of the project root, the configuration, the bridge, the engine, Python and version control |
| `/level-build-check` | Every check runs, the report is written into the project's run folder, and the findings are reported |
| "Add a row of street lamps to the level" | The principles load first, the requirements and decisions are settled, then the steps run with a read-back and the evidence is handed over |

## Common changes

| What to change | Say to the agent |
| --- | --- |
| The principles of level work | "Change this in the principles skill: ..." |
| How a tool is used | "Change this in the tool skill: ..." |
| The project's own scene standards | "Register this scene standard: ..." |
| A new check | "Add a check, with its broken sample and self-test" |
| A configuration key | "Add a configuration key: ..." |

## Other

### Configuration

| Key | Content | Layer |
| --- | --- | --- |
| `engine_cmd` | the editor's command-line executable | project |
| `bridge_url` | the editor bridge address | project |
| `bridge_server` | the bridge server name, `unreal-mcp` by default | project |
| `python` | the Python that runs the checks | machine |
| `houdini_hython` | Houdini's `hython` | machine, overridable per project |

Project configuration lives in the project's own local folder `LocalFile/level-build/local.json`, which the project's ignore file already excludes; machine defaults live in `local.json` in the plugin directory. For the same key, the project value wins. The template is `local.example.json`.

### Privacy

Machine-local values go only into `local.json`, which is never committed. The checks reject drive letters, user home paths, local ports and tokens in committed content.
