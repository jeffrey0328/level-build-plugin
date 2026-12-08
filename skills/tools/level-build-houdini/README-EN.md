# level-build-houdini

[中文](README.md)

The tool skill for producing procedural level assets with Houdini: build the project, cook it, export it, and prove each export by reading it back in a new headless process. It ships inside the level-build-plugin and depends on no other skill.

## Install

Install the plugin that carries it, through the agent app you are running in:

```
Install the plugin "level-build-plugin" into the agent app you are currently running in.
Repo: https://github.com/jeffrey0328/level-build-plugin.git
Steps:
1. First read and follow this agent app's current plugin spec (plugin directory, entry file, how plugins are loaded). Do not edit files until that spec is read.
2. Following that spec, clone this repo into this agent app's plugin directory, using the folder name "level-build-plugin".
3. After the install, run the plugin's doctor tool and confirm whether the hython path exists.
```

## Features

- Picking the Houdini version and the driver: the version follows the input project and the path comes from the plugin's configuration.
- Keeping the delivered project editable: the generation logic stays in nodes and the delivery branch has explicit output nodes.
- The cook and export steps: confirm the output node cooks, then export in the delivery format.
- Baking material-layer weights: continuous weights from the UV domain that matches the mesh, a four-layer blend encoded into RGBA, and an ID map from the dominant layer.
- The read-back in a new headless process: reload the project, check counts, bounding box and UVs, and import the exported FBX into an empty session to compare.
- A clear line between the two proofs: the Houdini read-back proves the file, and the level's own read-back proves what entered the level.

## How to use

Resident: it loads when a conversation turns to generating or exporting level assets with Houdini; no `@` is needed.

| You say | What happens |
| --- | --- |
| "Make a set of rocks with Houdini and export them for the level" | The version and driver are settled, the project is cooked and exported, the exports are read back in a new process, and the project file and exports are handed over |
| "Bake a set of material-layer weights for the ground" | The continuous weights and the ID map are baked by the material-layer steps, and the read-back checks each channel separately |
| "Houdini does not start" | The version, the license category and the headless state are checked before it is called a licensing problem |
| "Is the export fine?" | The read-back record is shown, and the tool it ran in is named |

## Common changes

| What to change | Say to the agent |
| --- | --- |
| How the version and driver are picked | "Change how the Houdini version and driver are picked" |
| The export steps | "Change the Houdini export steps" |
| What the read-back checks | "Change what the read-back checks" |
| The preview requirements | "Change the preview requirements" |
