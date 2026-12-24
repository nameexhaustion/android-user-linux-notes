---
devices: [TB710FU, YLE-W09]
component: Qualcomm's Vulkan driver, inputs and outputs that share a location
status: workaround-tested
---

# Pipelines fail with VK_ERROR_UNKNOWN on Qualcomm when shader values share a location

▤ Lenovo TB710FU · Android 16 · Adreno 750, Qualcomm driver 512.762<br>
▤ Honor YLE-W09 · Android 16 · Adreno 829, Qualcomm driver 512.842

- **Symptom:** creating a graphics pipeline returns `VK_ERROR_UNKNOWN`. Under Mesa Zink, Firefox crashes when it starts.
- **Cause:** the driver can't handle some ways of packing several values into one location between two shader stages.
  Zink's shaders use them.
- **Fix:** in the shaders, or in a driver layer that rewrites them: pass one whole `vec4` per location, and give
  integers locations of their own.
  - **Workarounds for users:** use the Turnip driver instead.

## What to do

**These failed:**

- a location that holds both an integer and a float;
- a fragment shader input that is only component 1 of a location;
- a location that the two stages divide into components differently.

**This worked,** for every 32-bit value between the stages:

1. Declare each location as one `vec4` on both sides, and pick the components inside the shader.
2. Move integers to unused locations. They stay `flat`.
3. Change both sides together. That includes the per-vertex arrays of geometry and tessellation shaders. When only the
   vertex shader wrote a full `vec4`, a geometry shader that still read a single `float` got wrong values.

**Don't split into single floats** instead. The pipelines are then accepted, but component 2 arrives as a copy of
component 0.

## How to check

In [Piglit](https://piglit.freedesktop.org/) under Zink, the `fbo-copyteximage*` tests and `fbo-mipmap-copypix` crash
with this fault.

## Tested on

- TB710FU, first on 3 October 2026, and YLE-W09 on 19 October 2026. On both, switching the rewrite off brought back the
  same crashes in Firefox and Piglit.
- Driver 512.800 wasn't tested with the rewrite off.
- Arm's driver has [a related fault](../mali/textures-one-colour-zink-fixed-function.md): it reads zeros from such
  inputs. The same rewrite helps there.
- Pipelines can fail with the same error for
  [two outputs with one name](two-fragment-outputs-same-name-pipeline-fails.md) or
  [`OpCopyLogical`](opcopylogical-shader-compilation-failed.md).

## References

- Vulkan:
  [shader interface matching](https://docs.vulkan.org/spec/latest/chapters/interfaces.html#interfaces-iointerfaces-matching)

**Also searched as:** varying · Component decoration · `layout(location, component)` · WebRender · vkCreateGraphicsPipelines
