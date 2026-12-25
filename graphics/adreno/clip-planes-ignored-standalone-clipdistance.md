---
devices: [TB522FU, YLE-W09]
component: Qualcomm's Vulkan driver, clip and cull distances
status: workaround-tested
---

# Clip planes and gl_ClipDistance have no effect on Adreno under Mesa Zink

▤ Lenovo TB522FU · Android 16 · Adreno 830, Qualcomm driver 512.800.76<br>
▤ Honor YLE-W09 · Adreno 829, Qualcomm driver 512.842.44, cull distances only

- **Symptom:** parts of a model that a clip plane should cut away are still drawn. This can affect section
  views in CAD and modelling programs, and portals or water in games.
- **Cause:** the driver respects these outputs only inside one `gl_PerVertex` block. Zink declares each as
  a separate variable, and the driver then ignores it.
- **Fix:** in a driver layer or shader generator: put the outputs into one `gl_PerVertex` block.
  - **Workarounds for users:** use Turnip.

![A round part with a clip plane through its middle. On the left the part is whole. On the right its front half is cut away and the inside shows.](assets/clip-plane-ignored.svg)

*Illustration. The part is invented. The fault was seen in Piglit's tests, not in a CAD program.*

## What to do

In vertex, tessellation evaluation and geometry shaders, declare `Position`, `PointSize`, `ClipDistance`
and `CullDistance` as members of one block, and change every access to match. Adding the `ClipDistance`
capability alone doesn't help. Outputs for transform feedback were left as they are and still fail.

A layer that rewrites shaders in `vkCreateShaderModule` misses shaders passed directly in a pipeline's
stage, which `VK_KHR_maintenance5` allows.

## How to check

Run Piglit's `clip-distance` and `arb_cull_distance` tests. When clipping fails, a pixel that should be
black is drawn: "expected 0 0 0 0, observed 255 255 255 255".

## Details

| Separate output | 512.800.76 | 512.842.44 |
|---|---|---|
| `ClipDistance` | ignored | works |
| `CullDistance` | ignored | ignored |
| Either one, in a block | works | works |

| Piglit | Before | With a block |
|---|---:|---:|
| Broad OpenGL set of 6,545 subtests, 512.800 | 6,181 pass | 98 more pass, none worse |
| Cull tests, 512.800 | 10 of 20 | 20 of 20 |
| Cull tests, 512.842 | 11 of 20 | 20 of 20 |

On the TB522FU, Turnip passed all 57 clip-distance tests without a change. Qualcomm's driver passed 41.

## Tested on

- Mesa 26.0.8 with Zink, in Piglit. No CAD program or game was tried.
- The fault wasn't confirmed with a Vulkan program outside Zink.

**Patches from xp:** [zink-cull-distances-emulated-beside-native-clip-distances](<../../patches/mesa/zink-cull-distances-emulated-beside-native-clip-distances.patch>)

**Also searched as:** `gl_CullDistance` · BuiltIn · section plane
