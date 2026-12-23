---
devices: [TB710FU, TB522FU]
component: Qualcomm's Vulkan driver (shader compiler), through Mesa Zink
status: workaround-tested
---

# Blender shows the cube but no floor grid on Adreno 750

▤ Lenovo TB710FU · Android 16 · Adreno 750, Qualcomm driver 512.762.37<br>
▤ Lenovo TB522FU · Android 16 · Adreno 830, Qualcomm driver 512.800.76

- **Symptom:** Blender's default scene shows its solid cube, but the floor grid and the coloured axes
  are missing.
- **Cause:** Qualcomm's shader compiler misreads the flag that switches the grid on when the shader
  indexes an array with a zero stored as a float and reinterpreted as an integer. Why it does is
  unknown.
- **Fix:** in a layer above the driver: replace the reinterpreted constant with an integer one, and hide
  `VK_KHR_push_descriptor` from Zink.
  - **Workarounds for users:** run Zink on Turnip.

![Two Blender windows with the same cube. On the left the floor is empty. On the right it has a grid with a red and a green axis.](assets/blender-grid.svg)

*Illustration of the default scene. The view is simplified.*

## What to do

- **In a layer above the driver,** make two changes and test each with the original scene:
  1. Hide `VK_KHR_push_descriptor` from [Mesa Zink](https://docs.mesa3d.org/drivers/zink.html). With
     it, the grid's geometry isn't drawn at all.
  2. In the SPIR-V, replace each `OpBitcast` of a constant with an `OpCopyObject` of a constant that
     has the destination type and the same bits.

  xp makes both changes on Qualcomm's driver.
- **As a user,** run OpenGL on
  [Mesa Turnip](https://docs.mesa3d.org/drivers/freedreno.html#turnip) instead of Qualcomm's driver.
  It drew the grid. Blender's own Vulkan backend did too, but only with xp's layer: on the driver alone it crashes, because of
  [`OpCopyLogical`](opcopylogical-shader-compilation-failed.md) and the
  [number of swapchain images](../../linux/apps/blender-vulkan-crash-swapchain-images.md).

## How to check

Start Blender with `--gpu-backend opengl`, look for the floor grid, then compare with Turnip. If the cube is missing too, look at
[the threaded OpenGL fault](blender-solid-objects-missing-glthread.md) first.

Test with Blender's own shader. Small shaders with the same reinterpreted index, or a comparison with
the same constant, gave correct results.

## Details

[Blender's grid fragment shader](https://github.com/blender/blender/blob/v5.0.1/source/blender/draw/engines/overlay/shaders/overlay_grid_frag.glsl)
reads a flag that decides whether to draw the grid. Zink gives a constant the type of its first use, so
one zero shared by float and integer code became a float zero, and each integer use reinterpreted it.
One of those uses is the index of the uniform block that holds the flag. With that index the flag read
as if the grid were off.

The shader has 20 such conversions. Replacing only the one in the block index restored the grid, and
replacing any other one alone did not.

| Same floor crop, default scene, Adreno 750 | Grid pixels |
|---|---:|
| Qualcomm's driver, original shader | 2,266 |
| Qualcomm's driver, constants converted | 43,882 |
| Turnip | 43,887 |

With the constants converted, no colour value in the view differed from Turnip's by more than 1.

The push-descriptor change follows earlier Adreno workarounds in yuzu (commit `58d420937c`) and
DuckStation (`src/util/vulkan_device.cpp` at `697599c4`, lines 314–331). DuckStation described a problem
on Adreno driver v502. The constant-index comparison comes from xp's tests.

## Tested on

- ▤ TB710FU, Blender 5.0.1, with threaded OpenGL off so that the cube stays visible.
- ▤ TB522FU: the grid also disappears without the constant change, and needs
  [a second change, first found on Adreno 829](blender-grid-missing-adreno-829.md). The pixel counts and
  the Vulkan backend were not repeated there for this fault.
