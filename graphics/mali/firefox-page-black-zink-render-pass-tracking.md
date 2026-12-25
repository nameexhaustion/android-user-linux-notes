---
devices: [PKM110, LDY-AN00]
component: Mesa Zink's render-pass tracking on Arm's Mali driver
status: workaround-tested
---

# Firefox's page goes black under a working toolbar on Mali

📱 OPPO PKM110 · Mali-G615, driver r44p1<br>
📱 Honor LDY-AN00 · Android 17 · Mali-G1-Ultra, driver r54p1

- **Symptom:** after the first few frames the page is black. The toolbar still works.
- **Cause:** with Zink's render-pass tracking on, two of its savings together make Mali lose the page's
  tiles: it discards the depth buffer after each tile, and it prepares a tile for reading before
  anything reads it. Why the driver fails on this is unknown.
- **Fix:** in Zink: store depth and stencil at the end of the pass, and issue a colour image's barrier
  only when a draw samples it. Both changes are needed.
  - **Workarounds for users:** start Firefox with `ZINK_DEBUG=norp`, which turns tracking off.

![Two Firefox windows. On the left the toolbar is intact and the page below it is black. On the right the page is there.](assets/firefox-mali-black-tiles.svg)

*Illustration. The page is invented.*

## What to do

**In Zink,** change it in both places: store depth and stencil at the end of the pass, and issue a colour
image's barrier only when a draw samples it. Neither change alone helps. They keep tracking on, but turning
it off is the faster choice here (see [Details](#details)).

**As a user,** set `ZINK_DEBUG=norp` for Firefox. Don't carry the setting over to Qualcomm's driver, where
`norp` [causes stale tiles](../adreno/firefox-stale-tiles-zink-norp.md).

## How to check

Restart Firefox with and without `ZINK_DEBUG=norp` on the same page, and scroll. If Chrome is black as
well, see [black browser windows on Mali](chrome-firefox-black-windows-dynamic-state.md).

## Details

A recording of Firefox drawing a page was replayed and compared with software rendering.

| | PKM110, r44p1 | LDY-AN00, r54p1 |
|---|---:|---:|
| Wrong frames, tracking on | 18 of 18 | 18 of 18 |
| Wrong frames, tracking on with both changes | 0 | 0 |
| Speed with `norp` | 202–214 fps | 351–395 fps |
| Speed with tracking and both changes | 148–154 fps | 279–283 fps |

Replays with `norp` on the PKM110 had one to three differing frames, put down to upload timing. In a
separate comparison of every frame at the start of the recording, 40 of 41 were wrong with tracking and
none with `norp`.

A small Vulkan program with the same pattern drew correctly on both drivers, so the trigger needs more
than those two steps.

## Tested on

- Firefox 158 on the PKM110's screen. Replays on both phones.

**Patches from xp:** [zink-arm-rp-tracking-keeps-depth-and-defers-sampling-barrier](<../../patches/mesa/zink-arm-rp-tracking-keeps-depth-and-defers-sampling-barrier.patch>)

**Also searched as:** WebRender · black page
