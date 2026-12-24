---
devices: [TB522FU]
component: ZUI launcher, Recents in Desk mode
status: observed
---

# Lenovo's launcher keeps one CPU core fully busy in Desk mode

▤ Lenovo TB522FU · Android 17 (ZUXOS 2.5.10.028) · launcher 18.6.0.0891

- **Symptom:** in Desk mode, the process `com.zui.launcher` uses 98 to 100% of a CPU core although nothing moves on
  the screen. The launcher still reacts normally.
- **Cause:** a preview card in the hidden Recents view asks for a new layout again and again, without any pause.
- **Fix:** none known.
  - **Workarounds for users:** partial: switch Recents to two rows with adb, then leave Desk mode and enter it again. The
    load then seemed to stop, but it wasn't measured.

## What to do

1. Run `adb shell settings --user 0 put system user_overview_show_as_grid 1`.
2. Leave Desk mode and enter it again. Without this step the load stayed at 99.5%.
3. Measure the load again, as described below.

To undo it, run `adb shell settings --user 0 delete system user_overview_show_as_grid`. The setting was absent
before.

Opening Recents on the tablet's screen and going back to the home screen also stops the load, but only until you
bring a window to the front again.

Leaving and entering Desk mode may be enough without the setting. That wasn't tried.

## How to check

`adb shell top -H` shows the launcher's main thread near 100%. To confirm that it is this fault, run
`adb shell dumpsys activity -c com.zui.launcher/.drawer.CustomModeLauncher` a few times. The first message in the
main queue is always `com.android.quickstep.views.r`, and it is already due. That class name can change with the
launcher's version.

## Details

| State | Main thread, share of one core |
|---|---:|
| Desk mode, a window in front | 98–100% |
| Recents open on the tablet | 5.2% |
| Home screen, 44 s after Recents | 0.04% |
| The same window in front again | 99.3% |

In a sample of 3.09 s, the thread used 3.07 s of CPU time and the launcher drew no frame. A trace showed about
212,000 callbacks per second.

In the launcher's code, the callback lines up a desktop card with the button for a new desktop. While a layout is
pending, it schedules itself again at once, and it doesn't check whether Recents is visible. What left the
layout pending in the first place is unknown.

## Tested on

- One tablet with an HDMI monitor as a second desktop, on 26 November 2026.
- Battery use and heat were not measured. Later launcher versions were not checked.

**Also searched as:** `100% CPU` · high CPU usage · DesktopTaskView · battery drain
