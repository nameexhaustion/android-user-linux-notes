---
devices: [TB710FU, YLE-W09, TB522FU]
component: "Qualcomm's Vulkan driver: VK_EXT_extended_dynamic_state and VK_EXT_color_write_enable, through Mesa Zink"
status: workaround-tested
fixed_in: "Qualcomm 512.842, the first tested version without the fault"
---

# Firefox is black or its icons are garbled with Zink on Qualcomm's driver 512.762

▤ Lenovo TB710FU · Android 16 · Adreno 750, Qualcomm driver 512.762<br>
▤ Honor YLE-W09 · Android 16 · Adreno 829, Qualcomm driver 512.842, not affected

- **Symptom:** Firefox for Linux shows a black window, or a page with garbled toolbar icons. Blender's EEVEE renders
  come out black, and its viewport hangs.
- **Cause:** two Vulkan extensions are offered but broken. With `VK_EXT_extended_dynamic_state`, draws read the wrong
  vertex data. With `VK_EXT_color_write_enable`, nothing is written to the picture.
- **Fix:** in Zink, or in a layer above the driver: hide `VK_EXT_extended_dynamic_state` on this driver. Zink then
  leaves the other one unused too.
  - **Workarounds for users:** use the Turnip driver instead.

![The same browser window three times. First its toolbar icons are heaps of dark splinters. Then the whole window is black. Last, the icons are whole: back, forward, reload, home, star, download and menu.](assets/firefox-toolbar-garbled.svg)

*Illustration with an invented page. The shape of the garbled icons is invented too: the record says only that they were garbled. Each of the two extensions causes one of the faults.*

## What to do

1. **For Zink, hide the first extension.** Zink uses `VK_EXT_color_write_enable`, and the second and third dynamic state
   extensions, only together with it.
2. **For other programs, hide both,** or don't use them on this driver.
3. **On Mesa before 26.2.6,** also carry the fix for
   [black triangles in Chrome](../mesa/chrome-black-wedges-zink-pipeline.md). Zink had that fault whenever the extension
   was missing.

## How to check

| Shown to Zink | Result on 512.762 |
|---|---|
| `VK_EXT_extended_dynamic_state` | Garbled icons in Firefox's toolbar. Piglit's `fbo-copyteximage-simple` fails. Triangle strips aren't drawn |
| Both | Firefox black, Blender's render black. About 90 more Piglit tests fail, out of 1,799 |
| Neither | None of these faults |

## Details

On 512.842, Piglit, Firefox and an EEVEE render were right with both extensions shown. xp still hides them there,
because showing them brought no speed: glmark2 scored 689 and 656, against 701 and 660 with them hidden, and the first
EEVEE render of a process took about a second longer.

## Tested on

- TB710FU in October 2026, and YLE-W09 on 19 October 2026, with Firefox 158 and Blender 5.0.1.
- ▤ Lenovo TB522FU (Adreno 830, driver 512.800), on 24 November 2026: no difference was seen in Firefox's toolbar or
  Piglit's `fbo-copyteximage*`. Whether Zink really used the extensions there wasn't confirmed.
- Black windows on Arm's driver have [their own page](../mali/chrome-firefox-black-windows-dynamic-state.md). It is the
  same extension, but another fault.

## References

- Mesa: [`zink_screen.c`](https://gitlab.freedesktop.org/mesa/mesa/-/blob/main/src/gallium/drivers/zink/zink_screen.c),
  where Zink drops the extensions that depend on the first. On 23 December 2026 it didn't yet turn it off for Qualcomm's
  driver.

**Also searched as:** EDS1
