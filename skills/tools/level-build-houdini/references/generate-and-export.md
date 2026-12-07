# Generate and export with Houdini

**How to read:** steps 1–8 apply to every generation or export task; § Version and license check when a run fails to start or looks unlicensed.

| Need | Section |
| --- | --- |
| Pick the Houdini version and the way to drive it | § Pick the version and the driver |
| Build a new project or edit an existing one | § Build or edit the project |
| Cook, then export FBX, native geometry, caches, textures | § Cook, then export |
| Confirm version, license category and headless state | § Version and license check |

## Pick the version and the driver

1. Use the Houdini version that matches the input project. The executable is the `houdini_hython` value from the plugin's configuration; the doctor tool reports whether that file exists.
2. When a Houdini bridge that connects to the right version and supports headless sessions is already available, use it. Otherwise drive the Houdini Object Model with that version's `hython` — no window needed.

## Build or edit the project

3. Write a short Python script in the working directory, then run it with that version's `hython`.
4. For an existing project, load it with `hou.hipFile.load()` and save a copy or update the original file as the task asks.
5. For a new project, keep the editable generation logic and parameters in Houdini nodes (SOPs and the rest) and give the delivery branch explicit `OUT_*` nodes.
6. Save with `hou.hipFile.save()` in the file format the current license allows — for example `.hiplc` for an Indie license.

## Cook, then export

7. Check that the output node cooks before exporting in the delivery format.
   - **FBX:** use the FBX ROP under `/out` and call `render()`.
   - **Native geometry and caches:** call `geometry().saveToFile()` on the output node.
   - **Textures:** bake them from a Houdini bake node, or read cooked attributes or sampled values with `hython` and write the image yourself.
8. Export paths inside the project go under `$HIP/Export/…`, so the project and its outputs move together.

## Version and license check

Confirm the version, the license category and the headless state before running scripts:

```powershell
& $houdiniHython -c 'import hou; print(hou.applicationVersionString(), hou.licenseCategory(), hou.isUIAvailable())'
& $houdiniHython 'build_or_export.py'
```

`hou.isUIAvailable()` returns `False` in a headless session. When the executable fails only inside a restricted shell with DLL relocation or startup errors, retry the native executable under the current environment's permission rules. Read the machine's license output before treating it as a licensing problem.
