---
devices: [TB710FU]
component: Mesa Zink on Qualcomm's Vulkan driver, with ZINK_DEBUG=norp
status: workaround-tested
---

# Firefox tiles flash solid or show old content on Adreno with ZINK_DEBUG=norp

▤ Lenovo TB710FU · Android 16 · Adreno 750, Qualcomm driver 512.762

- **Symptom:** moving the pointer over a page makes rectangles flash in a solid colour or show content
  from elsewhere.
- **Cause:** `ZINK_DEBUG=norp` turns off Zink's render-pass tracking. Zink then starts a tile with its
  depth buffer marked as disposable, and Qualcomm's driver keeps only the tile's background colour.
  Why the driver drops the rest is unknown.
- **Fix:** in Zink: ignore depth and stencil invalidation on this driver.
  - **Workarounds for users:** remove `norp` from `ZINK_DEBUG`.

![Eight frames of a page while the pointer moves over it. With norp, a rectangle of the page is one flat colour in frame 2 and an unrelated picture in frame 4. Without norp every frame is correct.](assets/firefox-qualcomm-stale-tiles.svg)

*Illustration. The page, the order of the frames and the places that fail are invented.*

## What to do

**In Zink,** make it ignore depth and stencil invalidation on this driver, as xp does. An invalidation is
only a hint, so ignoring it is safe, and replay speed did not change. This is needed only where `norp` has
to stay on for another reason.

**As a user,** look for `norp` in the environment of the running Firefox, since a wrapper or launcher may
set it.

On Mali the advice is the opposite: there `norp`
[cures a black page](../mali/firefox-page-black-zink-render-pass-tracking.md).

## How to check

The rectangles follow the 1024 × 512 tiles in which WebRender, Firefox's renderer, caches a page.
Restart Firefox with and without `norp` and move the pointer over the same page. Software rendering
should be clean.

Smaller black steps in a remote desktop are a
[video decoder fault](../video-codecs/firefox-black-blocks-qualcomm-av1-minimum-size.md).

## Details

WebRender draws every tile with one shared depth buffer, clears part of it, and invalidates it after
the tile. A recording of Firefox's drawing commands was replayed and compared with software rendering.
A frame counts as wrong when more than 2,000 pixels differ by over 48 in any channel.

| Replay on the TB710FU | Wrong frames of 2,658 |
|---|---:|
| `norp` | 1,818 |
| Render-pass tracking on | 0 |
| `norp`, without the depth invalidations | 0 |
| `norp`, without the colour invalidations | 1,818 |
| `norp`, with Zink ignoring depth and stencil invalidation | 0 |

## Tested on

- Firefox Developer Edition 159.0b2 on the TB710FU. With the Zink change, the flashing stopped on
  screen too.
- This does not explain every report of rectangles on Turnip. They were also reported there, but one
  affected frame replayed on Turnip was clean.

**Patches from xp:** [zink-keep-invalidated-depth-without-rp-tracking-on-qualcomm](<../../patches/mesa/zink-keep-invalidated-depth-without-rp-tracking-on-qualcomm.patch>)

**Also searched as:** picture cache · glInvalidateFramebuffer · solid tiles
