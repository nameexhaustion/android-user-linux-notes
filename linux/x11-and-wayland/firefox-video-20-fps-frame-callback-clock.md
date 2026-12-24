---
devices: [TB710FU]
component: Wayland compositors' frame callback times, read by Firefox
status: workaround-tested
---

# Firefox plays 30 fps video at about 20 fps because of the compositor's frame callback times

▤ Lenovo TB710FU · Android 16 · Snapdragon 8 Gen 3 · Adreno 750 · 144 Hz

- **Symptom:** video in Firefox is choppy on one Wayland compositor. A 30 fps clip gets a new picture after about 5
  refreshes, then after 9, with hardware and software decoding alike.
- **Cause:** Firefox takes a frame callback's time as the time of the screen's refresh, but only if it is within 50 ms
  of its own monotonic clock. The compositor counted milliseconds from its own start, so Firefox never used them.
- **Fix:** in the compositor: send `CLOCK_MONOTONIC` milliseconds, of the refresh itself, in frame callbacks.

## What to do

- Send the low 32 bits of the monotonic time in milliseconds with `wl_callback.done`. Use the time of the refresh that
  the callback belongs to, not the time at which you send it.
- Use the same clock for input events. xp changed both together.

The Wayland protocol leaves the clock open: it says "in milliseconds, with an undefined base". So another clock isn't
against the rules, but Firefox then falls back to the moment at which it handles the callback.

## How to check

Run Firefox with `WAYLAND_DEBUG=1` and compare the number in `wl_callback.done` with `/proc/uptime` in milliseconds. On
a machine that hasn't slept, they should be close.

Count the pictures in a screen recording. The page's own `requestVideoFrameCallback` isn't a measure here: it still
reported 24.8 a second when the recording showed all frames.

## Details

| Clip, after the change | In the screen recording |
|---|---|
| H.264, 30 fps | 28.7 new pictures a second, in order |
| VP9, 60 fps | 58.3 new pictures a second |

Frame callbacks already followed the screen's refresh before this change. If yours don't, fix
[that](video-uneven-frame-callbacks-not-on-vsync.md) first.

## Tested on

- Firefox 157 in xp's compositor, 30 September 2026. Other compositors were not tested.
- The 50 ms rule was read in Firefox's source. It was still there on 23 December 2026.

## References

- Firefox:
  [`WaylandVsyncSource::VisibleWindowCallback`](https://github.com/mozilla-firefox/firefox/blob/main/widget/gtk/WaylandVsyncSource.cpp)
- Wayland: [`wl_surface.frame`](https://wayland.app/protocols/wayland#wl_surface:request:frame)

**Also searched as:** choppy video · judder
