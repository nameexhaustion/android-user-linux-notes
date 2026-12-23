---
devices: [YLE-W09, TB522FU]
component: Qualcomm's Vulkan driver (shader compiler), through Mesa Zink
status: workaround-tested
---

# Blender's floor grid is missing on Adreno 829 and 830

▤ Honor YLE-W09 (MagicPad 4) · Adreno 829, Qualcomm driver 512.842.36<br>
▤ Lenovo TB522FU · Android 16 · Adreno 830, Qualcomm driver 512.800.76

- **Symptom:** Blender's solid view has no floor grid, even with the
  [workaround for Adreno 750](blender-grid-missing-adreno-750.md).
- **Cause:** the grid shader reads the same flag in both arms of a branch and again after it, and the
  last read comes back wrong. Which compiler step is at fault is unknown.
- **Fix:** in a layer above the driver: read the flag once at the start of the function and reuse the
  result.
  - **Workarounds for users:** run Blender on Turnip (tested on Adreno 830) or on the CPU.

![Two Blender windows with the same cube. On the left the floor is empty. On the right it has a grid with a red and a green axis.](assets/blender-grid.svg)

*Illustration of the default scene. The view is simplified.*

## What to do

- **If you generate SPIR-V,** look for a uniform word that a function reads in several blocks through
  constant indices. Load it once in the function's entry block and replace the later loads with copies.
  Check the optimized code too, in case the repeated loads return. xp rewrites the shaders this way on
  Qualcomm's driver.
- **As a user,** try Blender on [Mesa Turnip](https://docs.mesa3d.org/drivers/freedreno.html#turnip).
  `LIBGL_ALWAYS_SOFTWARE=1` also draws the grid, but renders on the CPU.

## How to check

Compare the same view on Qualcomm's driver and on llvmpipe, Mesa's CPU renderer. Read the active
framebuffer in a Blender `POST_PIXEL` draw handler. The usual screenshot operation sometimes returned an
older frame here.

Keep the original shader as a control. Writing the flag, or anything derived from it, to the output
makes the read correct and hides the fault.

## Details

[Blender's grid fragment shader](https://github.com/blender/blender/blob/v5.0.1/source/blender/draw/engines/overlay/shaders/overlay_grid_frag.glsl)
reads the flag in either arm of a perspective test, then again where they join. That third read said
"no grid", so the shader took its no-grid path. Forcing the final test to pass drew the grid, so the
code after it is sound. Loading the flag once before the branch also drew it.

| Adreno 829, one floor crop | Grid pixels |
|---|---:|
| Qualcomm's driver, repeated reads | 0 |
| Qualcomm's driver, one early read | 34,196 |
| llvmpipe | 34,025 |

| Adreno 830, lower half of the view | Pixels that differ from the background |
|---|---:|
| Qualcomm's driver, repeated reads | 14,628, with no grid lines visible |
| Qualcomm's driver, one early read | 68,933 |
| Turnip | 80,654 |

The two tests count different areas, and neither matches the crop used for Adreno 750, so compare
numbers only within a table.

These changes did not help: `spirv-opt --ssa-rewrite` or `-O`, `Volatile` loads, and literal
descriptor indices. The result looks as if the compiler reuses the load from the arm that did not run.

## Tested on

- ▤ YLE-W09 with Blender 5.0.1, and ▤ TB522FU, both through
  [Mesa Zink](https://docs.mesa3d.org/drivers/zink.html). Turnip was not tried on the YLE-W09.
