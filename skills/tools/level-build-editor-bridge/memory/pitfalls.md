# Pitfalls

What went wrong while a bridge run used this skill, and what to do next time.

## Distilled

Empty until the log shows a pattern.

## Log

### Bridge answers from the wrong editor

- **Applies to:** live-editor reads and changes when more than one editor runs on the machine.
- **Symptom:** `editor_state` names a different project and level than the session's project; reads look plausible but describe another level.
- **Cause:** the remote-control HTTP port has one default; the first editor binds it, a later editor logs a bind failure and serves no HTTP at all, so the bridge endpoint reaches the first editor.
- **Do next time:** verify the project in `editor_state` before trusting any read; find the intended editor process and the bind-failure line in its log; the port setting sits in the editor's project settings (not editor preferences) and changing it restarts the HTTP server live; then talk to the new port directly over the remote-control HTTP API. Turned into steps: `references/usage.md` § When the bridge answers from the wrong editor.
- **Logged:** 2026-12-09

### Statement-mode Python output comes back empty

- **Applies to:** `execute_python` over the bridge.
- **Symptom:** statement mode returns empty output although the code ran; print and log capture nothing.
- **Cause:** this bridge build returns the evaluated-expression value, not statement-mode log output.
- **Do next time:** run one evaluated expression; for multi-step code, exec a code string inside the expression and return the result variable. Capability confirmed in `references/tool-map.md`.
- **Logged:** 2026-12-09

### Loaded landscape proxies are not the whole landscape

- **Applies to:** measuring landscape size or heightmap resolution through the bridge in a world-partition level.
- **Symptom:** the actor list shows a small proxy window (11×11 observed) while the full grid is much larger (32×32 observed, 8129×8129 vertices); a resolution derived from loaded actors alone is wrong.
- **Cause:** world partition loads only the proxies near the editor camera; landscape info objects and heightmap textures are not exposed to Python or to remote property reads.
- **Do next time:** union the bounds of all streaming-proxy actor descriptors from the world-partition blueprint library's no-argument descriptor getter (it includes unloaded actors); cross-check with the grid indices carried in proxy names and the grid spacing; vertices = quads + 1 per axis. Turned into steps: `references/usage.md` § Measuring a world-partition landscape's full size.
- **Logged:** 2026-12-09
