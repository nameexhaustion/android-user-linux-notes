---
devices: [TB710FU, TB522FU]
component: Qualcomm's Vulkan driver, compute shader compiler
status: workaround-tested
fixed_in: "Qualcomm 512.842, the first tested version that renders correctly"
---

# Blender EEVEE renders too dark on Adreno because the world light is missing

▤ Lenovo TB710FU · Android 16 · Adreno 750, Qualcomm driver 512.762<br>
▤ Lenovo TB522FU · Android 16 · Adreno 830, Qualcomm driver 512.800

- **Symptom:** in an EEVEE render, faces lit only by the world are nearly black. Faces lit by a lamp
  look almost right.
- **Cause:** Qualcomm's compiler appears to lose the result of a comparison that a shader reuses later,
  so EEVEE adds up the world light wrongly.
- **Fix:** in a driver layer: repeat the comparison at each branch of the shader instead of reusing an
  earlier result. Qualcomm's driver 512.842 rendered correctly without this.
  - **Workarounds for users:** render with OpenGL on Turnip, or use a Qualcomm driver from 512.842.

![Two renders of a cube. The face away from the lamp reads 14 on the left, nearly black, and 52 on the right.](assets/blender-eevee-world-light.svg)

*Drawn from measured values: the red readings of the first two rows [below](#details), shown as grey. The
shape and angle of the cube are invented.*

## What to do

- **In a driver layer,** repeat the comparison at each branch of a compute shader instead of reusing an
  earlier result, and make sure the compiler can't merge the two again. xp does this before 512.842.
- **As a user,** the Cycles renderer is a correct alternative where Turnip isn't available. Blender's
  own Vulkan backend doesn't avoid the fault, since it uses the same driver.

## How to check

Render Blender's default scene with `blender -b -E BLENDER_EEVEE -f 1`, once with Turnip and once with
Qualcomm's driver, and compare the red channel on the shaded face.

## Details

| OpenGL render on the TB710FU, red out of 255 | Shaded face | Lit face | Top | Background |
|---|---:|---:|---:|---:|
| Turnip | 52 | 129 | 163 | 59 |
| Qualcomm, no change | 14 | 120 | 159 | 59 |
| Qualcomm, comparisons repeated | 52 | 129 | 163 | 59 |

The shader at fault remaps EEVEE's sphere probe. It sums values in three passes, and the third pass
branches on comparisons made for the first two. Replacing that sum with a simple loop also restored the
light, while extra memory barriers did not. Blender's Vulkan backend gave 6 on the shaded face without
the change, and 52 with it.

On the TB522FU the shaded face read 3 without the change and 51 with it.

## Tested on

- Blender 5.0.1 on the two tablets above. The render was correct without the change on ▤ Honor YLE-W09
  with driver 512.842.
- The compiler's internal fault was not examined.

## References

- [Blender #147176](https://projects.blender.org/blender/blender/issues/147176) reports missing world
  light with Qualcomm's Vulkan driver on Windows. It looks like the same fault.

**Also searched as:** world lighting · spherical harmonics · compiler bug · dark render
