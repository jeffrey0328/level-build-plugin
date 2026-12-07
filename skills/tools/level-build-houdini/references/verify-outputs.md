# Read back what Houdini produced

**How to read:** § Reload and inspect for a saved project; § Read back the handover format for each exported format; § Previews for images; § Hand over for what the delivery carries and how it enters the level.

| Need | Section |
| --- | --- |
| A saved project | § Reload and inspect |
| An exported file | § Read back the handover format |
| Images | § Previews |
| Delivery | § Hand over |

## Reload and inspect

- Reload the saved project in a new `hython` process and read the agreed output nodes and their cook information.
- For geometry, check the point count, the primitive count, the bounding box, the orientation and the UV (and any other required) attributes against the task.

## Read back the handover format

- Read back every handover format. For example import the FBX into an empty session with `hou.hipFile.importFBX()` and compare size after unit conversion, topology and UVs.
- For textures, check the resolution and the channels.
- When checking RGBA weights, read each channel separately: an ordinary image preview treats Alpha as transparency.

## Previews

- Inspect exported textures or offline renders directly with an image viewer.
- From cooked geometry, depth or masks, build section views, top views, channel images or shaded previews.
- State whether an image is an offline render or a preview composed from geometry and attributes.

## Hand over

- Deliver the project file, the required exports and the links to the images used for viewing.
- Say in which tool the read-back ran; the receiving side's own import test decides the final result.
- When the export goes into a level, the level's own read-back records what was imported (the verification reference of the principles skill). The Houdini read-back proves the file, not the level.
