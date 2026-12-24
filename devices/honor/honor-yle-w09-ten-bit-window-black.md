---
devices: [YLE-W09]
component: Display of 10-bit layers on the Honor YLE-W09
status: workaround-tested
---

# Parts of Blender's window are black on the Honor MagicPad 4 because the window uses 10-bit colour

▤ Honor YLE-W09 · Android 16 (MagicOS 10) · Snapdragon 8 Gen 5 · Adreno 829, driver 512.842

- **Symptom:** Blender's viewport, panels and timeline are black, although Blender draws them correctly.
- **Cause:** the tablet shows a 10-bit window's transparency even when the window is marked opaque. Blender
  leaves these areas fully transparent, so they come out black.
- **Fix:** in the app: choose an EGL config with 8 bits for each colour, or draw with alpha 1.
  - **Workarounds for users:** with Mesa's Zink driver, set `allow_rgb10_configs=false`.

![Two Blender windows. With a 10-bit window the viewport, the side panel and the timeline are black. With an 8-bit window all three are drawn.](assets/ten-bit-window-black.svg)

*Illustration. The black areas are the ones recorded. Their layout and contents are invented.*

## What to do

**In your own app,** choose an EGL config with 8 bits for each colour. Don't take the first config in the list,
because EGL sorts those with more colour bits to the front. If you need 10 bits, clear and draw with alpha 1.

**To run Blender or another OpenGL program with Mesa's Zink driver,** put this in `~/.drirc`:

```xml
<driconf>
  <device driver="zink">
    <application name="Default">
      <option name="allow_rgb10_configs" value="false"/>
    </application>
  </device>
</driconf>
```

For a quick try, Mesa also takes the option from the environment: `allow_rgb10_configs=false blender`.
The entry above was tested in a system-wide configuration file, the environment variable wasn't.

The option changes only OpenGL windows. Vulkan programs can still open a 10-bit window for HDR.

## How to check

Look for the window in `adb shell dumpsys SurfaceFlinger`. With this fault its buffer has the format
`RGBA_1010102`. If the picture is right with Mesa's software renderer but black on both Qualcomm's driver and
Turnip, the drawing itself is probably fine.

If only the floor grid is missing,
[a shader fault](../../graphics/adreno/blender-grid-missing-adreno-829.md) is the cause.

## Details

An 8-bit Android window can use a format without transparency, `RGBX_8888`. The window system here had no such
form for 10 bits: a 10-bit OpenGL window becomes `RGBA_1010102`, whose alpha values stay in the buffer. The
compositor marked the layer as opaque, which should make Android ignore them.

Whether MagicOS, Qualcomm's display hardware or its driver ignores that mark is unknown.

## Tested on

- Blender 5.0.1 in a Linux environment on 19 October 2026. It was black with Qualcomm's driver and with Turnip,
  and right with both after the change. It was right with llvmpipe before it.
- No other program was recorded with this fault. Other devices weren't compared.

**Also searched as:** A2B10G10R10 · rgb10a2 · alpha 0 · eglChooseConfig · black viewport · black timeline · opaque layer
