---
devices: [TB522FU]
component: ZUI window manager, launch bounds with Desk mode off
status: workaround-tested
---

# Floating windows always open at the same size on Lenovo's ZUI

▤ Lenovo TB522FU · Android 17 (ZUXOS 2.5.10)

- **Symptom:** on the tablet's own screen, every new floating window opens as the same tall, narrow window near
  the right side, whatever size the app asks for.
- **Cause:** with Desk mode off, ZUI replaces the requested position and size with its own.
- **Fix:** none known. With Desk mode off, apps can't change the size themselves.
  - **Workarounds for users:** turn Desk mode on, or resize the window by one of its bottom corners.

![The tablet's screen twice. On the right, four requested window sizes from 600 by 400 to 3760 by 2420 pixels. On the left, the one tall window of 1265 by 2048 pixels that opened each time, near the right edge.](assets/zui-fixed-floating-size.svg)

*Drawn from measured values. The largest request's exact position was not recorded, and the wallpaper is
invented.*

## What to do

**In an app:**

- `ActivityOptions.setLaunchBounds` works on this screen only in Desk mode. Don't assume it took effect: read the
  window's real size from `getCurrentWindowMetrics()`.
- In Desk mode, keep the bounds on the screen yourself. ZUI accepted some that were partly off it or larger than
  it.

**Workarounds for users:**

- **With Desk mode off,** drag a bottom corner. The sides and the top corners don't resize. If you drag too far,
  the window goes full screen when you let go.
- **With adb,** set a window's edges yourself: `adb shell am task resize <task id> 300 300 1500 1300`. The
  numbers are left, top, right and bottom. `adb shell am stack list` shows the task ids.

## How to check

`adb shell settings get system zui_ov_desktop_mode` prints `1` with Desk mode on. Launch an activity with
launch bounds, then compare them with the task's bounds in `adb shell dumpsys activity activities`.

## Details

The screen is 3840 × 2560 pixels in landscape, at 400 dpi.

| Where | What happened to the request |
|---|---|
| Tablet, Desk mode off | Always 1265 × 2048 (33% × 80% of the screen), at x 2417 or 2048, y 256 |
| Tablet, Desk mode on | 11 of 13 requests used exactly; the others got 2764 × 1843. In a later series about every other launch got that default |
| Monitor, 1920 × 1080 | Usually used exactly, even far off screen; now and then 1382 × 777 |
| Monitor, just after the user went back to the tablet's screen | Always 1382 × 777 |

With Desk mode off, an app couldn't resize its open window either. Starting itself again with new bounds and
`Window.setLayout` changed nothing. `AppTask.moveTaskTo`, new in API 37, threw a `SecurityException` about a
missing permission.

ZUI's limits for resizing by hand, also with Desk mode off, are 791 × 1280 to 3264 × 2048 pixels. The window went
full screen when dragged to about 3,415–3,465 pixels wide or 2,135–2,153 tall.

## Tested on

- A small test app that did nothing else, on one tablet in landscape. Portrait was not tried.
- In Desk mode, an app did resize its own open window by starting its activity again with new bounds, in the one
  run made.
  The bounds changed; [the visible frame may not follow](lenovo-zui-resized-window-keeps-old-frame.md).
- Other Lenovo models were not tested.

**Also searched as:** freeform · window size · desktop mode · 1265x2048
