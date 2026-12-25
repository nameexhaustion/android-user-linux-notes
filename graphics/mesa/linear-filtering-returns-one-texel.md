---
devices: [SM-S731B]
component: Mesa Zink on Samsung's Xclipse driver (formats without linear filtering)
status: workaround-tested
---

# Some textures look blocky instead of smooth on Xclipse 940

📱 Samsung SM-S731B (Galaxy S25 FE) · Xclipse 940, driver SPAL 25.3.3

- **Symptom:** in OpenGL through Mesa Zink, textures in some formats show one texel's colour where two
  should blend.
- **Cause:** Samsung's driver has no linear filtering for 16-bit normalized, 32-bit float and depth
  formats, and says so. Zink still offers OpenGL's linear filter for them.
- **Fix:** in Zink: fetch the four neighbours and blend them in the shader. In a program: choose another
  format, or filter in the shader.

![Two neighbouring texels, enlarged. On the left one grey jumps to the other, and the sample halfway reads 204. On the right they blend, and it reads 128.](assets/xclipse-linear-midpoint.svg)

*Drawn from the values of the two-texel test below. Only the point halfway was sampled; the rest shows
how the two filters work.*

## What to do

- **In Zink,** check the format of the actual image view, since old OpenGL formats are replaced with
  others. For a 2D fragment sample without mip filtering:
  1. Pair the image with a nearest sampler that keeps the wrap and border settings.
  2. Fetch the neighbours with a hardware gather and interpolate.
  3. Don't rely on `SPV_KHR_fma`, which this driver doesn't support. When Mesa 26.2 changed how it
     emits a strong fused multiply-add, the filter stopped drawing. The weak form works.
- **In a Vulkan program,** look for the
  [linear filtering feature](https://docs.vulkan.org/refpages/latest/refpages/source/VkFormatFeatureFlagBits.html)
  before you use a linear sampler. Where it is missing, use another format or blend in the shader.

xp carries the Zink change as a patch.

## How to check

Put two neighbouring texels of 51 and 204 in the texture, sample halfway between them with linear
filtering and no mip filtering, and stay away from the border.

| Expected | On the affected path |
|---|---|
| 127 or 128 | 204, the second texel |

The fault first appeared as failures in [Piglit](https://piglit.freedesktop.org/)'s border-colour test,
`texwrap`. Some of its integer and stencil cases also crash, but they crash on software renderers too.
[Piglit fixed](https://gitlab.freedesktop.org/mesa/piglit/-/commit/6713420eb0791f07f6f589bd6b70184b432cf092)
a strict-aliasing error in that test's setup. Count a crashed case as unknown, because it never reached
its later checks.

## Details

Of the 148 subtests in the affected `texwrap` groups, 74 failed before the Zink change and all passed
after it. A separate check passed with changes of view, shader and wrap mode, and with a bound sampler
replaced.

| Median GPU time for one 1024 × 1024 draw, prototype | Nearest | Blended in the shader |
|---|---:|---:|
| R32F | 0.150 ms | 0.149 ms |
| RGBA32F | 0.148 ms | 0.359 ms |

An independent report, in the xclipse-driver project (`docs/findings.md`, 2026-10-17, revision
`5db14805`), describes the same behaviour for float and 16-bit normalized formats. Its workaround ran in
RADV, Mesa's AMD driver.

## Tested on

- 📱 SM-S731B, through [Mesa Zink](https://docs.mesa3d.org/drivers/zink.html) on Samsung's driver.
- The Zink change covers 2D sampling only. Mip filtering, anisotropy and other shader operations keep
  the old behaviour.
- In a private build of Mesa 26.2.4, edges with 4× multisampling also had no intermediate shades on this phone.
  Hiding `VK_EXT_sample_locations` restored them. Mesa 26.0.8 was fine, and the released 26.2.4 was not tested.

**Patches from xp:** [zink-bilinear-filtering-on-xclipse](<../../patches/mesa/zink-bilinear-filtering-on-xclipse.patch>)

**Also searched as:** `GL_CLAMP` · bilinear
