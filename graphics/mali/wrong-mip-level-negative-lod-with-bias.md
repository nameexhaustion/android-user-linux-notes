---
devices: [LDY-AN00]
component: Arm's Vulkan driver r54p1, texture level selection
status: observed
---

# textureLod picks a mip level that is too small on Mali r54p1 with a negative LOD and a LOD bias

📱 Honor LDY-AN00 · Android 17 · MediaTek MT6993 · Mali-G1-Ultra MC12, Arm driver r54p1<br>
📱 OPPO PKM110 · Android 16 · Mali-G615 MC6, Arm driver r44p1, not affected

- **Symptom:** a texture looks blurrier than it should where a shader asks for a negative level of detail
  and the texture has a positive bias.
- **Cause:** the driver raises the negative level to 0 before it adds the bias. Vulkan adds the bias first
  and limits the result afterwards.
- **Fix:** in the shader: leave the bias at 0 and add it to the level yourself. This follows from the cause
  and wasn't tried.

![The same texture of an exit sign. At level 2 its letters are blocky and blurred, at level 1 they are clear.](assets/wrong-mip-level.svg)

*Illustration of a level of -1 with a bias of 2: the driver picks level 2 instead of level 1. The texture is invented, and its pixels are drawn as squares.*

## What to do

With a level of -1 and a bias of 2, the result should be level 1. This driver uses level 2, as if the
shader had asked for 0.

Replace `textureLod(tex, uv, lod)` with `textureLod(tex, uv, lod + bias)`, and set
`GL_TEXTURE_LOD_BIAS`, or `mipLodBias` in Vulkan, to 0. Few programs combine a negative level with a bias.

## How to check

Give each mip level its own colour, then sample with a negative level and a positive bias. In Piglit, run
the `textureLod` and `textureProjLod` variants of `tex-miplevel-selection`. They pass with `-nobias`.

## Details

On r54p1, 30 variants of the test failed. All 101 failing cases in them had a negative level and a positive
bias, and each got the level for 0 plus the bias. The variants passed on r44p1, and with Zink on Mesa's
software Vulkan driver.

## Tested on

- Piglit with Mesa Zink on Arm's driver. The fault wasn't confirmed with a Vulkan program outside Zink, and
  no application is known to show it.
- Arm drivers between r44p1 and r54p1 weren't tested.

**Also searched as:** blurry texture
