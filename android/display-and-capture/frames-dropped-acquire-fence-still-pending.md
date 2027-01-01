---
devices: [TB522FU, LDY-AN00]
component: SurfaceFlinger, buffers whose acquire fence hasn't signalled
status: workaround-tested
---

# On the Lenovo TB522FU, SurfaceFlinger drops frames submitted in time because their acquire fence is still pending

▤ Lenovo TB522FU · Android 17 (ZUXOS 2.5) · Snapdragon 8 Elite · 120 and 144 Hz

📱 Honor LDY-AN00 · Android 17 (MagicOS 11) · 120 Hz (threshold comparison only)

- **Symptom:** a page glides after a flick, then jumps ahead. On the Lenovo some frames never appear even though the
  app handed them to Android in time.
- **Cause:** the acquire fence tells Android when drawing is done. On the Lenovo, SurfaceFlinger found the fence still
  pending when it checked the buffer. It skipped that buffer and took the next one.
- **Fix:** if the fence is still pending close to the deadline, ask for the next refresh. Try both 6 and 2 ms as the
  cutoff. Count how often the picture stands still as well as how many frames disappear.

## What to do

These steps apply to compositors, video players and games that draw through `ASurfaceTransaction`.

1. Just before you submit the buffer, check its acquire fence without waiting (`poll()` with a timeout of 0).
2. If it's still pending with less than 6 ms left to the deadline, pass the next timeline's vsync ID to
   `ASurfaceTransaction_setFrameTimeline`.
3. Move the frame by at most one refresh. Don't aim the following frame at an earlier refresh than this one.

**Why 6 ms?** In the first Lenovo trace at 120 Hz, most dropped frames had less time left than that, and ordinary
frames had about 10 ms. With the 6 ms rule, which xp used in that test, drops fell from 2.95% to 0.06%. xp now
defaults to 2 ms by choice. The tests don't settle which is better in general.

**Why try 2 ms too?** Asking for the next refresh gives the buffer time to finish, but the old picture can stay on
screen for another refresh. At 2 ms you move fewer frames. While Chrome glided between swipes on the Lenovo at
144 Hz, 55 frames went missing instead of 1, yet the page stood still on only 9% of refreshes instead of 30%.
The more frequent updates cost xp and Chrome together an extra 86 ms of CPU time per second (8.4%).

## Choosing between 6 and 2 ms

At 2 ms the picture stood still less often on both devices, but more frames were skipped. The table counts each
refresh that repeated a position on the Lenovo. On the Honor it counts long gaps between updates, whatever their
length. Compare the two settings on each device separately.

| Device and measure | 6 ms | 2 ms |
|---|---:|---:|
| Honor at 120 Hz, intervals over 12.5 ms | 616 / 6,944 (8.87%) | 274 / 7,352 (3.73%) |
| Honor, skipped layer frames | 30 | 38 |
| Lenovo at fixed 144 Hz, refreshes that repeated a position | 1,022 / 3,421 (29.87%) | 296 / 3,413 (8.67%) |
| Lenovo, skipped layer frames | 1 | 55 |

At 2 ms each update cost less CPU time on average on both devices, but there were more updates per second.
On the Honor the extra CPU time came to 9 ms per second (0.81%) during and between swipes.

Long drags on a heavier page on the Honor went the same way: long gaps fell from 135 of 1,093 (12.35%) at 6 ms
to 42 of 1,189 (3.53%) at 2 ms, while skipped layer frames rose from 4 to 6.

**On three other devices the rule never acted.** While Chrome scrolled on the Lenovo TB336FU
at 90 Hz, the Honor YLE-W09 at 120 Hz and the OPPO CPH2343 at 60 Hz, the rule moved no frame at 6 or 2 ms.

**A skip can give you a jump and then a pause.** At 2 ms on the Lenovo at 144 Hz, the page typically jumped
about two refreshes' worth of motion. In all 52 skips we could follow in the same glide, the new position then
stayed on screen for at least two refreshes.

**Moving a frame to a later refresh rarely caused such a pause.** In a separate comparison, the new position
stayed for at least two refreshes after only 4 of 383 moves without a skip, but after all 87 skips we could
follow. Five more skips had no usable next interval. This comparison pooled glides on the Honor at 120 Hz and
the Lenovo at 120 and 144 Hz.

## How to check why a frame disappeared

Record a Perfetto trace with the `gfx` category and SurfaceFlinger's frame timeline. Compare successive display
timestamps to see how long each picture stayed up. A missing layer frame number tells you a frame was skipped.
To find out why, look for `fence unsignaled` and `shouldLatchUnsignaled false` in SurfaceFlinger's commits,
followed by a commit that takes two of your transactions.

- **Lenovo at 144 Hz.** All 55 skipped buffers at 2 ms in the table reached Android before xp's estimated deadline.
  SurfaceFlinger found each fence still pending, then took the next buffer instead.
- **Honor at 120 Hz.** Many skipped buffers reached Android after xp's estimated deadline. What caused the skips
  is unknown. The Honor tests here compare the two cutoffs only.

**A late fence alone doesn't tell you the frame was lost.** In two more Lenovo runs at 144 Hz and 2 ms, all 42
buffers skipped between swipes had fences that signalled after the chosen deadline. But so did 38 of 2,360
displayed buffers with usable timings.

## What the 6 ms rule fixed on the Lenovo at 120 Hz

In the first test the rule removed almost all drops. The median time to the screen stayed the same, but the
slowest frames took longer.

| | Without | With the later timeline |
|---|---|---|
| Dropped frames | 186 of 6,296 (2.95%) | 4 of 6,424 (0.06%) |
| Commits that skipped a pending fence | 155 | 2 |
| Draw to screen, median | 10.4 ms | 10.4 ms |
| Draw to screen, slowest 1% | 15.0 ms | 17.8 ms |

Only 70 frames were moved, and the frames after each kept the later timeline until a pause. Most moved frames
appeared at about the usual time, though a gap of two refreshes followed 20 of them.

**When it won't help.** With many windows in ZUI's desktop mode, 17.5% of frames were still dropped. The GPU
was missing its deadlines for combining the windows, which moving a frame doesn't fix.

## Tested on

- Lenovo at 120 Hz on 10 December 2026. One minute of flings by hand in Chrome for Linux in xp, once with
  the 6 ms rule and once without it.
- The 6 and 2 ms table uses Chrome runs on 27 December 2026 with performance hints off. Each run had 34 short
  swipes. The Honor rows cover swipes and the glides between them, four runs per setting. The Lenovo rows cover
  only the glides, two runs per setting at fixed 144 Hz. Other apps and refresh rates may need different cutoffs.
- The long drags and the TB336FU, YLE-W09 and CPH2343 runs were made on 27 December 2026, two runs per setting.
  The three devices had about 1,430 to 3,230 matched frames per setting over both runs.
- How SurfaceFlinger decides was read from the trace, not from its source.

## See also

[Black blocks and old frames](black-blocks-old-frames-missing-acquire-fence.md), which appear when the fence
isn't passed on at all.

**Also searched as:** Dropped Frame · `ASurfaceTransaction_setBuffer` · jank
