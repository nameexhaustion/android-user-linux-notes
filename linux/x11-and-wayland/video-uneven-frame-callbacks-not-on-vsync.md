---
devices: [TB710FU]
component: Wayland compositors that time frame callbacks with their own clock
status: workaround-tested
---

# Browser video stutters because the Wayland compositor doesn't follow the screen's refresh

▤ Lenovo TB710FU · Android 16 · Snapdragon 8 Gen 3 · Adreno 750 · 144 Hz

- **Symptom:** video in Chrome is uneven, although the decoder keeps up. In a 30 fps clip, some pictures stay for one
  step and others for three, instead of two each. Software decoding looks the same.
- **Cause:** browsers plan their frames by the compositor's frame callbacks. These came from a 16.7 ms timer that
  started again at each drawing, and `wl_output` reported 60 Hz on a 144 Hz screen.
- **Fix:** in the compositor: send frame callbacks on the display's refresh, report the real refresh rate, and offer
  `wp_presentation`.

## What to do

1. **Draw and send callbacks on the display's refresh.** On Android, `AChoreographer_postVsyncCallback` gives it. Ask
   for it only while there is something to draw, and keep a slow timer as a fallback.
2. **Report the real rate** in `wl_output.mode`, and again when it changes.
3. **Offer `wp_presentation`,** which Chrome also uses, and report when each frame reached the screen.
4. **Take the callback's time from `CLOCK_MONOTONIC`,** or
   [Firefox stays choppy](firefox-video-20-fps-frame-callback-clock.md).

If Chrome's scrolling then follows the finger one refresh late, see
[the page on presentation times](chrome-frames-one-refresh-late-presentation-times.md).

## How to check

In a page, note the time of each `requestVideoFrameCallback` in Chrome. For 30 fps the gaps should be nearly equal.

| Chrome, 30 fps clip | Before | After |
|---|---|---|
| Median gap | 35 ms | 34.7–34.9 ms |
| Slowest tenth | 56–62 ms or more | 34.7–34.9 ms |
| Gaps over 50 ms | 15–20 of 60 | None |

At 60 fps on a 144 Hz screen the gaps can't be equal: they alternate between 2 and 3 refreshes.

## Tested on

- Chrome for Linux in xp's compositor, 30 September 2026, with H.264, HEVC, VP9 and AV1 clips. The changes were made
  together, not measured one by one.
- Firefox stayed choppy until its callback times were fixed too.

**Also searched as:** `wl_surface.frame` · judder · choppy video · stutter
