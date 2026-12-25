---
devices: [TB336FU, PKM110, SM-S731B]
component: Mesa Zink's GL_LUMINANCE4_ALPHA4 format on Arm's and Samsung's drivers
status: workaround-tested
---

# GL_LUMINANCE4_ALPHA4 textures swap brightness and transparency on Mali and Xclipse

▤ Lenovo TB336FU · Android 15 · Mali-G57 MC2, driver r38p1<br>
📱 OPPO PKM110 · Mali-G615, driver r44p1<br>
📱 Samsung SM-S731B · Xclipse 940, driver SPAL 25.3.3

- **Symptom:** in an OpenGL program with this old texture format, opaque black comes out as transparent
  white.
- **Cause:** Zink stores the format as a packed four-bit pair, and Arm's and Samsung's drivers read the
  two halves the wrong way round.
- **Fix:** in Zink: treat the format as unsupported on both drivers, so that Mesa picks another one. Zink already does
  this for NVIDIA's driver, under the name `broken_l4a4`.

![Two samples of one texture. The left one is fully transparent, so only the checkerboard behind it shows. The right one is solid black.](assets/mali-l4a4-swapped.svg)

*Drawn from measured values. The checkerboard is added to show transparency.*

## What to do

In Mesa's `zink_screen.c`, extend `driver_workarounds.broken_l4a4` to `VK_DRIVER_ID_ARM_PROPRIETARY`
and `VK_DRIVER_ID_SAMSUNG_PROPRIETARY`.
If you write the program, use an RGBA texture instead.

## How to check

Run `texwrap` from the [Piglit graphics tests](https://piglit.freedesktop.org/). The affected cases
expect RGBA (0, 0, 0, 255) and read (255, 255, 255, 0).

## Tested on

- With the change, all 27 failing `texwrap` checks passed on the two Mali devices.
- The SM-S731B swapped the values too, and the same change corrected them.
- Newer Mali drivers were not checked.

**Patches from xp:** [zink-l4a4-not-on-r4g4-on-arm](<../../patches/mesa/zink-l4a4-not-on-r4g4-on-arm.patch>) · [zink-l4a4-fallback-on-samsung](<../../patches/mesa/zink-l4a4-fallback-on-samsung.patch>)

**Also searched as:** R4G4
