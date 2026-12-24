---
devices: [TB710FU]
component: Wayland compositors' wp_presentation times and frame deadlines
status: workaround-tested
---

# Chrome's frames arrive one refresh late on Wayland because of the compositor's presentation times

▤ Lenovo TB710FU · Android 16 · Snapdragon 8 Gen 3 · Adreno 750 · 120 Hz

- **Symptom:** scrolling in Chrome for Linux is smooth, but the picture follows the finger one refresh later
  than it could.
- **Cause:** Chrome starts drawing at the moments that `wp_presentation` reports. If they fall at an unlucky
  point in the refresh, every frame is committed just after the compositor's deadline and waits for the next
  refresh.
- **Fix:** in the compositor: move the reported times back by less than one refresh, so that Chrome's commits
  land shortly before your deadline.

## What to do

1. **Measure three times** within one refresh: when Chrome's commit arrives, how long you need to submit it, and
   the display system's deadline.
2. **Shift the reported time.** Subtract less than one period from the real presentation time, so that it falls
   at the same point of the refresh as the deadline minus Chrome's drawing time and yours. Here that was 6 ms
   before the deadline: 4–5 ms for Chrome and 1 ms for the compositor.
3. **Keep a small safety margin.** Treat a deadline as missed only if it is closer than your own submit takes to
   be picked up. 0.5 ms was enough here. A margin of 3 ms sent every frame to the next refresh, and 0 gave 35
   late frames in a run.
4. **Never aim two frames at the same refresh.** The second replaces the first. That dropped every other frame
   for whole flings.

The reported times are then a little early, by less than one refresh.

## How to check

Record when commits arrive relative to the deadline. If nearly all arrive just after it, or inside your margin,
this is the fault. The time from submit to screen is then one refresh longer than in a native app.

## Details

| 120 Hz, scripted flings | Before | With the shift and the 0.5 ms margin | Chrome for Android |
|---|---|---|---|
| Delayed scroll frames | 3.2–3.3% | 1.0–1.9% | 3.3% |
| Submit to screen | 31–32 ms | 25 ms on average, 18 to 30 ms in single runs | 20 ms |

The two changes weren't measured separately. The remaining spread comes from Chrome: on Linux its display thread
and its page start from the same tick, so the page's frame sometimes arrives 1.5–2 ms too late and waits for the
next one.

Reporting the plain vsync times didn't help. Video at 60 fps dropped the same number of frames with and without
the shift.

## Tested on

- Chrome for Linux in xp's compositor on Android, in October 2026. Android gives a deadline for each frame in
  its frame timelines. A compositor that drives the display itself has its own.
- The 6 ms and 0.5 ms belong to this tablet and refresh rate. On an Honor LDY-AN00, a margin of 0.5 ms dropped
  94 frames of about 5,100 and one of 4 ms dropped 1, but the frames then came less evenly. Other rates, Firefox
  and `wp_fifo_v1` weren't tested.
- Buffers were already [released early](chrome-electron-drop-frames-buffer-released-late.md). Without that, late
  releases dominate.

**Also searched as:** BeginFrame · input latency · frame timeline · vsync phase · scroll latency
