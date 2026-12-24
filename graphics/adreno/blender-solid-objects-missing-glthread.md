---
devices: [TB710FU]
component: Mesa's threaded OpenGL (glthread) with Zink on Qualcomm's Vulkan driver
status: workaround-tested
---

# Blender's solid view loses its objects on Adreno with threaded OpenGL

▤ Lenovo TB710FU · Android 16 · Adreno 750, Qualcomm driver 512.762

- **Symptom:** Blender starts with the default cube missing from the solid view. Only its selection
  outline is drawn.
- **Cause:** unknown. It happens only with glthread, which moves OpenGL calls to a second thread in
  Mesa.
- **Fix:** none known.
  - **Workarounds for users:** start Blender with `mesa_glthread=false`.

![Two Blender windows. With threaded OpenGL on, only the cube's orange selection outline is left. With it off, the cube is solid.](assets/blender-glthread-solid-object.svg)

*Illustration. The view is simplified.*

## What to do

Try `mesa_glthread=false blender`. To make it permanent, put this in `~/.drirc`:

```xml
<driconf>
  <device driver="zink">
    <application name="Blender" executable="blender">
      <option name="mesa_glthread_app_profile" value="0"/>
    </application>
  </device>
</driconf>
```

## How to check

Start Blender several times and look at the solid view each time, since the fault may skip a start. If
the cube is there and only the floor grid is missing, you have
[a different fault](blender-grid-missing-adreno-750.md).

## Details

With glthread on, the cube was gone in almost every start. With it off, it was drawn in seven of seven
starts, and in three of three with the configuration above. Neither forcing Zink to synchronize nor
disabling the shader caches made a difference.

[Mesa !45088](https://gitlab.freedesktop.org/mesa/mesa/-/merge_requests/45088) fixes another way to
lose geometry during a draw. It is a possible lead, never tried against this case.

## Tested on

- Blender 5.0.1 on the TB710FU. Turnip did not need the workaround.

**Also searched as:** Workbench · missing cube
