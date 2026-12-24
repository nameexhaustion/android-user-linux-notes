---
devices: [SM-X610]
component: Arm's Mali Vulkan driver r38p1 (extended dynamic state), through Mesa Zink
status: workaround-tested
---

# Chrome and Firefox open black windows on Mali-G68

▤ Samsung SM-X610 · Android 16 · Exynos 1380 · Mali-G68, Arm driver r38p1

- **Symptom:** Chrome and Firefox for Linux open as black windows, while simple Vulkan and OpenGL ES
  demos work.
- **Cause:** with the Vulkan extension `VK_EXT_extended_dynamic_state`, nothing that Zink draws reaches
  the image. Clears still work. Which command fails is unknown.
- **Fix:** in a layer above the driver: hide the extension from Zink, which fixes both browsers.
  - **Workarounds for users:** start Chrome with `--use-angle=vulkan` or `--disable-gpu`.

![Two browser windows. The left one is completely black. The right one shows its toolbar and an animated aquarium.](assets/mali-black-browser.svg)

*Illustration. The aquarium stands for a WebGL test that ran after the fix. What was under the black
window is not known.*

## What to do

- **In a Vulkan layer or in Zink,** hide `VK_EXT_extended_dynamic_state` on the affected drivers. Zink
  then sets that state when it creates a pipeline. Hiding only `VK_EXT_extended_dynamic_state2` doesn't
  help.
- **For the version range,** use
  [ANGLE's rule](https://chromium.googlesource.com/angle/angle/+/2128904d0567f8630f2a96f2332949f42d45a451/src/libANGLE/renderer/vulkan/vk_renderer.cpp#6616):
  drivers before r44p1, and Job Manager GPUs from r46 up to but not including r51. xp hides both extensions in that
  range.
- **As a user,** start Chrome with `--use-angle=vulkan`, which keeps GPU drawing but bypasses Zink, or
  with `--disable-gpu`.

## How to check

Draw into an offscreen OpenGL ES framebuffer through [Zink](https://docs.mesa3d.org/drivers/zink.html)
and read it back after each step. Clears and uploads alone would miss the fault.

| Operation | With the extension | With it hidden |
|---|---|---|
| Clear, or upload a texture | Passes | Passes |
| Draw solid or textured shapes | No pixel changes | Passes |
| Draw without vertex attributes | No pixel changes | Passes |

If the toolbar works and only the page is black, it is
[another fault](firefox-page-black-zink-render-pass-tracking.md).

## Details

Changing the depth buffer or the vertex buffers, or turning off Zink's render-pass tracking, didn't
bring the shapes back. With the extension hidden, Firefox ran the WebGL aquarium at 39 frames a second.

ANGLE's range reflects several reports, not one test. In this guide's tests it is backed by one tablet
with black windows and by a milder failure on the TB336FU, below.

## Tested on

- ▤ SM-X610 with Chrome 155 and Firefox 157.
- ▤ Lenovo TB336FU (Mali-G57, also r38p1): with the extension shown, three more
  [Piglit](https://piglit.freedesktop.org/) tests fail. The browsers were not tried that way.
- **Not affected:** 📱 OPPO PKM110 (Mali-G615, r44p1) and the software renderer llvmpipe pass the test
  with the extension shown.

## References

- [GameNative/mesa #32](https://github.com/GameNative/mesa/pull/32) reports a similar fault with the same GPU and
  driver: DXVK draws nothing, because the driver ignores the vertex stride that is set while drawing. That can't be
  the whole cause here, since drawing without vertex attributes fails too.

**Also searched as:** black screen · EDS · GLES
