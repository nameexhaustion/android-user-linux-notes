---
devices: [TB522FU]
component: EGL frame pacing (back pressure)
status: timing-tested
---

# Limiting queued frames stops dropped frames but adds 66 ms of delay

▤ Lenovo TB522FU · Android 17 (ZUXOS 2.5) · Snapdragon 8 Elite · Adreno 830

- **Symptom:** after an app limits how far it renders ahead (back pressure), dropped frames disappear,
  but drawing and scrolling lag behind.
- **Cause:** frames wait longer in the queue. The median age of a frame when it was shown rose from 41
  to 107 ms, four refreshes of the 60 Hz panel.
- **Fix:** in the app: leave back pressure off for interactive windows, or measure the frame age before you turn it
  on. xp leaves it off by default.

## What to do

Compare the time from the start of rendering to the presentation of the frame, not only the number of
dropped frames. The drop count alone favours the slower setting.

## Details

Two EGL windows drew on the built-in 60 Hz panel with an HDMI monitor connected, two runs each.

| | Back pressure off | Back pressure on |
|---|---:|---:|
| Median frame age | 40.61 ms in both runs | 107.32, 106.68 ms |
| Dropped frames | 37 of 381, 45 of 409 | 0 of 372, 0 of 376 |
| Frames shown per second | 49, 52 | 53, 53.3 |
| Late frames | | 348 of 372, 255 of 376 |

A native client with three buffers gave the same picture. Its drops fell from 33 of 420 to 0,
but it showed slightly fewer frames (55.29 per second without, 54.71 and 53.57 with), and the slowest 5% of
its buffers came back 14.5–14.8 ms later. Its median didn't change.

## Tested on

- ▤ Lenovo TB522FU, 30 November 2026. Frame age starts when rendering starts, so it leaves out input processing. Input
  delay wasn't measured.
- 📱 Samsung SM-S731B (Android 17, 120 Hz) had no dropped frames with either setting and gained nothing:
  60.00 and 59.86 frames per second without, 59.57 in both runs with back pressure.

**Also searched as:** backpressure · frame latency · input lag · triple buffering
