---
devices: [TB710FU]
component: Mesa Zink's render-pass tracking
status: workaround-tested
---

# ChatGPT's window repeats part of a message with Mesa Zink

▤ Lenovo TB710FU · Android 16 · Adreno 750

- **Symptom:** in an idle window, the same message bubble appears at three heights, each copy cut off
  after two lines.
- **Cause:** Zink can split one drawing pass in two. It then applies the hint "discard this at the end
  of the pass" to the first half, and throws away pixels the second half needs.
- **Fix:** in Zink: don't discard an attachment at the end of a pass that can still split.
  - **Workarounds for users:** start the app with `ZINK_DEBUG=norp`. `GALLIUM_THREAD=0` also removed the fault.

![Two chat windows. On the left the first two lines of a message appear at three heights, each cut off flat. On the right the message appears once and complete.](assets/chatgpt-repeated-tiles.svg)

*Illustration. The conversation and the places of the copies are invented.*

## What to do

**In Mesa,** don't derive a `DONT_CARE` store from the threaded context's invalidation hint when a pass can
still split. The hint describes the end of the whole pass, and Zink chooses the store when a piece
begins, before it knows about a split. xp ships this change to Zink. It gives up the memory bandwidth saved
on attachments that really are discarded.

**As a user,** set the variable for this app alone. With Qualcomm's driver, `norp` causes
[stale tiles in Firefox](../adreno/firefox-stale-tiles-zink-norp.md).

## How to check

Compare with software rendering, which is clean. The pattern behind it is a tile
drawn with 4× antialiasing and a glyph upload between two draws, so other Chromium-based apps may be
affected too. Slowing the GPU down with
`ZINK_DEBUG=sync` doesn't help and can look worse.

## Details

The X window already held the wrong pixels, and the fault followed ChatGPT's own process rather than
Xwayland. A small program that repeats the pattern gave these results with Qualcomm's driver, on an
Adreno 829:

| Mesa | Bad tile checks |
|---|---:|
| With earlier fixes to the pass bookkeeping, without this change | 79 of 80 |
| The same, with `ZINK_DEBUG=norp` | 0 |
| With this change | 0 of 120 |

Those earlier fixes include [Mesa !45852](https://gitlab.freedesktop.org/mesa/mesa/-/merge_requests/45852),
which corrects related bookkeeping. ChatGPT still glitched with it.

Forcing Zink to read the pass information again is not a cure. It turned the repeated text into
white blanks: moving the pointer over a paragraph made it disappear.

## Tested on

- The ChatGPT desktop app, an Electron program, on Xwayland with Mesa 26.0.8. Qualcomm's driver and
  Turnip both showed the fault.
- The change was confirmed on screen on the TB710FU. It was not tried on screen with Turnip.
- Mali showed no fault, even with render-pass tracking on.

**Patches from xp:** [zink-tc-invalidate-hint-not-applied-to-a-pass-zink-ends-early](<../../patches/mesa/zink-tc-invalidate-hint-not-applied-to-a-pass-zink-ends-early.patch>)

**Also searched as:** Skia
