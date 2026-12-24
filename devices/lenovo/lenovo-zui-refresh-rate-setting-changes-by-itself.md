---
devices: [TB522FU, TB710FU]
component: ZUI "Intelligent" refresh rate, peak_refresh_rate setting
status: observed
---

# Lenovo's ZUI undoes a refresh-rate limit set with adb

▤ Lenovo TB522FU · ZUXOS<br>
▤ Lenovo TB710FU · Android 16 (ZUXOS 1.5)

- **Symptom:** you limit the screen to 90 Hz with `peak_refresh_rate`, and soon it runs at 120 Hz again.
- **Cause:** with the refresh rate set to "Intelligent", ZUI writes this setting itself. On the TB522FU it did so
  whenever a window appeared.
- **Fix:** none known that makes the limit hold. In your own app, ask for a rate with `preferredDisplayModeId`
  instead. The TB710FU follows it, though not always.
  - **Workarounds for users:** try another refresh rate than "Intelligent" in ZUI's display settings. This wasn't tested.

## What to do

- **In your own app,** ask for a rate with
  [`preferredDisplayModeId`](https://developer.android.com/reference/android/view/WindowManager.LayoutParams#preferredDisplayModeId).
  The TB710FU follows it. Its Intelligent mode can still choose another rate: in one series, a window that asked for
  30 Hz got 60.
- **For a benchmark,** don't assume that the limit holds. Record the screen's real rate during the whole run, and
  drop runs in which it changed.
- **Don't write the setting in a loop.** It took a write every 0.15 s to hold 90 Hz, and scrolling became less even
  (see Details).

## How to check

Run `adb shell settings get system peak_refresh_rate`, open a window, and run it again. For the screen's real rate,
use `adb shell dumpsys SurfaceFlinger`, which lists the active mode.

## Details

On the TB522FU, the same page was scrolled with the same swipes in Chrome for Linux:

| Value written every 0.15 s | Late frames | Runs |
|---|---:|---:|
| 90 | 16–18% | 3 |
| 120 | 3.6% | 2 |

A frame counts as late when it took more than 1.5 times the median. The constant writing may be part of the reason,
so this doesn't show that 90 Hz itself is worse.

On the TB710FU, the setting read 60 at one look and 120 at the next. The screen also reached 144 Hz.

The log on the TB522FU names `ZuiPerformanceService` and its `RefreshRateProvider`.

## Tested on

- TB522FU on 25 November 2026, TB710FU on 2 October 2026. Both had "Intelligent" selected.
- The other choices in ZUI's settings were not tried.

**Also searched as:** `min_refresh_rate`
