---
devices: [PKM110, TB336FU]
component: Arm's Vulkan drivers r38p1 and r44p1 under Mesa Zink, nullDescriptor
status: workaround-tested
---

# OpenGL runs on the CPU (llvmpipe) on a Mali GPU: Zink needs nullDescriptor

📱 OPPO PKM110 · Android 16 · Mali-G615 MC6, Arm driver r44p1<br>
▤ Lenovo TB336FU · Android 15 · Mali-G57 MC2, Arm driver r38p1

- **Symptom:** Vulkan programs use the GPU, but OpenGL programs run on the CPU. `eglinfo` names llvmpipe as the renderer.
- **Cause:** Mesa's Zink needs the Vulkan feature `nullDescriptor`, from `VK_EXT_robustness2` or `VK_KHR_robustness2`.
  These drivers don't have it, so Zink doesn't start.
- **Fix:** in the driver: offer the feature. A driver layer can stand in for it, as below. Mesa requires it on
  purpose, so this isn't a Mesa bug to report.

## What to do

**In a driver layer,** when the driver lacks the feature:

1. List `VK_EXT_robustness2` with `nullDescriptor` only. Leave `robustBufferAccess2` and `robustImageAccess2` off.
2. Take the extension's structures out of the calls before they reach the driver.
3. Replace each empty handle with a real, unused object: a buffer filled with zeros, a texel view of it, or a view of a
   1 × 1 image. Do so in descriptor writes, descriptor update templates and vertex buffer binds. If the driver has push
   descriptors or descriptor buffers, cover those too.

**The limit:** Vulkan promises zeros for a read through an empty descriptor. With these stand-ins a shader can read
something else. Zink leaves empty only what the OpenGL program doesn't use.

## How to check

```sh
eglinfo -B -p surfaceless            # llvmpipe as the renderer means the CPU
vulkaninfo | grep nullDescriptor     # nothing, or false for the GPU, means Zink can't use it
```

According to Mesa's source, Zink prints "Zink requires the nullDescriptor feature of KHR/EXT robustness2.". We didn't
record seeing it.

## Details

Mesa has required the feature since version 25.2.0. The change removed much of the code that handled drivers without it.
Older versions weren't tried.

These two drivers also lack [what Mesa 26.2 requires](../mesa/zink-26-2-needs-maintenance5.md). On r44p1, Chrome then needs
[one more extension](chrome-gpu-process-exits-no-vertex-divisor.md).

## Tested on

- PKM110, with Mesa Zink in xp, 1 October 2026. With the layer, `eglinfo` named Zink on the Mali-G615 for OpenGL and
  OpenGL ES, and `es2gears` drew correctly.
- TB336FU, October 2026: Zink ran with the layer. With the stand-in switched off, a test ran on llvmpipe.
- Arm's r54p1, on a Honor LDY-AN00, has the feature.

## References

- Mesa: [commit 0a2c3953](https://gitlab.freedesktop.org/mesa/mesa/-/commit/0a2c39539488), June 2025, "zink: require
  nullDescriptor feature" ([merge request 35722](https://gitlab.freedesktop.org/mesa/mesa/-/merge_requests/35722))
- Mesa: [Zink's requirements](https://docs.mesa3d.org/drivers/zink.html)

**Also searched as:** software rendering
