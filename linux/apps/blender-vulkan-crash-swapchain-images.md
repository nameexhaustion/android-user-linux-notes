---
devices: [TB710FU]
component: "Blender's Vulkan backend, GHOST_ContextVK"
status: workaround-tested
fixed_in: "Blender 5.4 (in development)"
---

# Blender's Vulkan backend crashes when the swapchain has more images than it expects

▤ Lenovo TB710FU · Android 16 · Snapdragon 8 Gen 3 · Adreno 750, Qualcomm driver 512.762

- **Symptom:** Blender 5.0 crashes with its Vulkan backend. Qualcomm's driver returned `VK_INCOMPLETE` from
  `vkQueueSubmit` just before, a result that the Vulkan specification doesn't allow for this call.
- **Cause:** Blender asks for 2 or 3 images but may get more. Above 5 in Blender 5.0, its list of frames moves in memory
  while the code still uses the old place, so it waits on a semaphore that no longer exists.
- **Fix:** fixed in Blender's development version 5.4, not in 5.3.1 or 5.2.6. In a driver layer: give Blender at most 5
  images.
  - **Workarounds for users:** switch Blender to its OpenGL backend with `--gpu-backend opengl`.

## What to do

**If you maintain a Vulkan driver, layer or window system,** this explains a crash in Blender only. An application must
accept more images than it asked for, so you do nothing wrong. xp gives an application named "Blender" at most 5 images
when it asks for 5 or fewer. Others get at least 7 in `MAILBOX` mode, for
[a good reason](../../android/display-and-capture/vulkan-mailbox-ten-times-slower-buffers-return-late.md).

**If you build Blender,** take commit
[`81e6c8ab`](https://projects.blender.org/blender/blender/commit/81e6c8ab2977058f1027b9628a5be9aa707fd1f9). It keeps the
frames in a `std::deque`, which can grow without moving them.

## How to check

Run Blender with the Vulkan validation layers. They report `VUID-vkAcquireNextImageKHR-semaphore-01780`: the semaphore
and the fence are both null.

## Details

| Blender | Images it can take |
|---|---|
| 5.0, 5.1 and 5.2, up to 5.2.6 | 5 |
| 5.3, up to 5.3.1 | 6 |
| 5.4, in development, since 3 December 2026 | Any number |

The table was read from the source of each release branch on 23 December 2026. Blender checks the number with an
`assert`, which release builds leave out.

## Tested on

- Blender 5.0 on the TB710FU, on 6 October 2026, with 7 images. With 5 images the window opened, the view turned, and an
  EEVEE render was right. That also needed
  [another fix](../../graphics/adreno/opcopylogical-shader-compilation-failed.md) for shaders.
- Blender's own fix was read, not run.
- The OpenGL backend ran on the same tablet, but
  [without the floor grid](../../graphics/adreno/blender-grid-missing-adreno-750.md).

**Also searched as:** recreateSwapchain · minImageCount · 81e6c8ab2977
