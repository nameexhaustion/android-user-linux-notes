---
devices: [TB710FU]
component: Android virtual displays that mirror a screen
status: workaround-tested
---

# A remote view stays one key press behind on a fast panel

▤ Lenovo TB710FU · Android 16 · Snapdragon 8 Gen 3 · 144 Hz panel

- **Symptom:** you type a letter and the device shows it at once, but the remote view doesn't. It can
  stay on the old picture for seconds, or until the next key press shows both letters.
- **Cause:** the mirroring tool asked for fewer frames than the panel shows. Android then updates the
  mirror only on some of the panel's refreshes, and a change that lands on another one waits until
  something else changes.
- **Fix:** in the mirroring tool, on Android 14 or later: request the panel's highest refresh rate and
  let the encoder drop the extra frames.

![Typing "cat" into a terminal in four numbered steps. With a 60 Hz mirror the viewer still shows only "c" after "a" is typed, and seconds later too; it catches up when "t" is typed. With a 144 Hz mirror it always matches the tablet.](assets/mirror-one-key-behind.svg)

*Illustration. The typed word is invented. Not every key press got stuck.*

## What to do

Build the mirror from a `VirtualDisplayConfig` with `setRequestedRefreshRate(rate)`, where `rate` is the
panel's highest rate, not the stream's. [A mirrored screen runs at 60 Hz](mirrored-screen-stuck-at-60-hz.md)
explains how a tool that runs as the shell user does this.

To send 60 fps from a 144 Hz panel, limit the encoder with `max-fps-to-encoder`. That limit can also drop
the last frame of a change, so set `repeat-previous-frame-after` to two frame times (33 ms at 60 fps).

Before Android 14 a tool can't ask for a rate, so the mirror runs at 60 Hz and may still get stuck on a
faster panel.

## How to check

Type slowly into a terminal on the device and watch the remote view. While it is stuck, the encoder
produces no frames, and the network has lost none.

## Details

- **Ruled out:** lost data and a frame held back in the viewer's decoder. Removing
  `max-fps-to-encoder` alone didn't help either.
- A burst of changes that ends on a skipped refresh, such as a letter and its caret, never reaches the
  encoder. SurfaceFlinger, Android's compositor, doesn't come back for it.
- The TB336FU never showed this. Its mirror already asked for its panel's full 90 Hz.

## Tested on

- xp's remote screen on the TB710FU, viewed from a YLE-W09, 12 November 2026. The mirror asked for 60 Hz
  before the change and 144 Hz after it. No stall was seen after the change.
- The value for `repeat-previous-frame-after` comes from reading the code and wasn't measured.

**Also searched as:** remote view stuck · one key behind · stale frame
