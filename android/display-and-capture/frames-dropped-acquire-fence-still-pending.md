---
devices: [TB522FU]
component: SurfaceFlinger, buffers whose acquire fence hasn't signalled
status: workaround-tested
---

# SurfaceFlinger drops frames that were submitted in time because their acquire fence is still pending

▤ Lenovo TB522FU · Android 17 (ZUXOS 2.5) · Snapdragon 8 Elite · 120 Hz

- **Symptom:** an app hands its buffers to a SurfaceControl layer in time, yet about 3% of the frames of a fling
  never appear. The next frame then jumps ahead.
- **Cause:** the GPU is still drawing the buffer when SurfaceFlinger picks up its layers. SurfaceFlinger skips a
  buffer whose acquire fence hasn't signalled, and the next frame replaces it.
- **Fix:** in the app: if the fence is still pending and the deadline is under about 6 ms away, name the next
  frame timeline in the transaction.

## What to do

This is for apps that draw through `ASurfaceTransaction`: compositors, video players, game engines.

1. Before you submit, poll the acquire fence without waiting (`poll()` with a timeout of 0).
2. If it is pending and the frame timeline you chose has its deadline less than about 6 ms away, use the vsync
   id of the timeline after it in `ASurfaceTransaction_setFrameTimeline`.
3. Don't aim the following frame at an earlier refresh than this one.
4. Don't move a frame by more than one refresh.

6 ms is a starting point from one trace: most dropped frames had less time left than that, and normal ones about
10 ms.

**It mostly doesn't delay the picture.** The moved frames still appeared at about the usual time, though 20 of 70 were followed by a gap
of two refreshes. According to the
trace, SurfaceFlinger treats a transaction for a later refresh as early, and then doesn't refuse it for a
pending fence.

## How to check

Record a Perfetto trace with the `gfx` category and SurfaceFlinger's frame timeline. Look for `fence unsignaled`
and `shouldLatchUnsignaled false` in SurfaceFlinger's commits, followed by a commit that takes two of your
transactions.

## Details

One minute of flings by hand in Chrome for Linux, shown by xp:

| | Without | With the later timeline |
|---|---|---|
| Dropped frames | 186 of 6,296 (2.95%) | 4 of 6,424 (0.06%) |
| Commits that skipped a pending fence | 155 | 2 |
| Draw to screen, median | 10.4 ms | 10.4 ms |
| Draw to screen, slowest 1% | 15.0 ms | 17.8 ms |

Only 70 frames were moved. Those after them kept the later timeline until a pause.

## Tested on

- One run each way on the TB522FU, on 10 December 2026. Differences of one or two points in other figures would
  be noise.
- With many windows in ZUI's desktop mode, 17.5% of frames were still dropped. The GPU was missing its deadlines
  for composition there, which this doesn't change.
- How SurfaceFlinger decides was read from the trace, not from its source.

## See also

[Black blocks and old frames](black-blocks-old-frames-missing-acquire-fence.md), which appear when the fence
isn't passed on at all.

**Also searched as:** Dropped Frame · `ASurfaceTransaction_setBuffer` · jank
