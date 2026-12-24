---
devices: [YLE-W09]
component: MagicOS screen mirroring
status: workaround-tested
---

# The first frames of a screen mirror have wrong colours on MagicOS while the screen is tinted

▤ Honor YLE-W09 · Android 17 (MagicOS 11) · Snapdragon 8 Gen 5 · Adreno 829

- **Symptom:** when a remote view of a tinted screen starts, bright green looks yellowish for the first
  five or six frames, then turns correct.
- **Cause:** the mirrored picture itself changes during that time, although the correction for the tint
  stays the same. Why it changes is unknown.
- **Fix:** in the mirroring tool: hold back the output for 200 ms after the mirror's first frame, then
  send the newest frame.

![A remote screen in its first frame, with a yellowish green patch, and after 141 ms, with a pure green one. The white patch is right in both.](assets/remote-start-green.svg)

*Drawn from measured values: the green is `#4BFE0D` in the first frame and `#00FC00` once settled. The window is invented.*

## What to do

This is for tools that mirror the screen and
[take a tint back out](../../android/display-and-capture/screen-share-tinted-by-night-light.md).

- Start a 200 ms timer at the mirror's **first frame**, not when you create the mirror.
- Keep only the newest frame while you wait, and send it when the timer ends.
- Limit the whole wait, so that a mirror without frames doesn't block. xp stops waiting 500 ms after it
  created the mirror.
- Skip the wait when you know that no tint is active. Such starts showed no change in colour.

## How to check

Show a page with white and bright green patches, start the mirror, and read both colours in the first ten
decoded frames. Check green as well as white: here white was right from the first frame (`#FDFDFD`) while
green started at `#4BFE0D` and settled at `#00FC00`.

## Details

**How long it lasts.** In one start, five wrong frames spanned 141 ms at the viewer. In four later ones,
six wrong frames took 159 to 198 ms.

**Why the correction isn't at fault.** In one traced start, the green that reached the correction changed
from (119, 223, 11) to (60, 220, 0). The same inverse transform was used for every frame, and it predicted
every corrected value.

**What the wait does.** In three starts with the wait, the first frame was off by 2, 0 and 0 levels.
Without it, the error was 75 levels on the same day. The viewer got its first picture about 190 to 230 ms
later.

**What didn't work.** Sending as soon as two frames look alike lets wrong frames through: frames that are
3 to 8 ms apart differ by only 2 or 3 levels while the colour is still changing.

## Tested on

- ▤ Honor YLE-W09 with xp's remote screen, on 1 and 2 December 2026.
- The tint came from xp's own Night Light at 4600 K, which adds a colour layer to the screen. Honor's Eye
  comfort works in the display hardware and wasn't the tint here.

**Also searched as:** cold start · MagicPad 4
