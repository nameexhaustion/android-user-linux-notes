---
devices: [YLE-W09]
component: SurfaceControl layers made by a tool run from the adb shell
status: observed
---

# A tint or overlay made over adb stays on the screen after its tool was killed

▤ Honor YLE-W09 · Android 16 (MagicOS 10)

- **Symptom:** a tool started with `app_process` tints the screen or draws over it. You kill the tool, and the layer
  stays. After several runs the tints add up.
- **Cause:** Android removes a dead process's layers only if they have no parent. A layer attached to one of the
  system's layers belongs to that parent and stays.
- **Fix:** in the tool: keep the real content in a container without a parent, and attach only a mirror of it.
  - **Workarounds for users:** restart the device.

## What to do

1. Build a container layer with no parent. Put everything you draw into it.
2. Call the hidden `SurfaceControl.mirrorSurface(container)`, and attach *that* mirror where it should appear.
3. If the tool is killed, its container goes with it. The mirror left behind is empty and draws nothing.
4. If the tool ends normally, detach first and wait until SurfaceFlinger has applied the change. A detach sent as the
   process ends gets lost.

**Don't let the container show by itself.** A layer without a parent appears on layer stack 0, which is the built-in
screen. Until this was handled, a tint meant for the monitor covered the tablet. So:

- create the container hidden;
- move it to a layer stack that no display uses, with the hidden `Transaction.setLayerStack`;
- show it only when its contents are in place.

Give each run a random name. Then a leftover from an earlier run isn't taken for the new layer.

## How to check

Kill the tool with `kill -9` and look at the screen. `adb shell dumpsys SurfaceFlinger` may still list the empty
mirror, which is harmless.

## Tested on

- xp's night-light helper on the YLE-W09, October 2026. Three tints stood on top of each other after three killed test
  runs, before the container was introduced.
- No separate record of a kill test with the container was found.

**Also searched as:** night light stuck
