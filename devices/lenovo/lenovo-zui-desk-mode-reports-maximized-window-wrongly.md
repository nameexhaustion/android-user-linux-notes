---
devices: [TB522FU]
component: ZUI Desk mode, window state and bounds given to apps
status: workaround-tested
---

# Lenovo's Desk mode gives an app the wrong state for its maximized window

▤ Lenovo TB522FU · Android 17 (ZUXOS 2.5.10), Desk mode

- **Symptom:** an app misjudges its own maximized window. Its Restore button does nothing, it lays itself out as if
  in split screen, or it can't bring a minimized window back.
- **Cause:** ZUI maximizes a window by enlarging it, and keeps it a floating window inside. The app can be told
  "full screen" instead, and can get bounds that are shifted down by the height of the status bar.
- **Fix:** in the app: compare the window's size, not its position or windowing mode, and restore
  minimized windows with a screen and bounds.

## What to do

For app developers, in Desk mode (the system setting `zui_ov_desktop_mode` is 1):

| Task | Don't rely on | Use instead |
|---|---|---|
| Tell whether the window is maximized | The windowing mode, or a bottom edge that touches the taskbar | Full width, and the height of the area above the taskbar or of the whole screen |
| Tell a split-screen half | `isInMultiWindowMode()` without a floating mode | The same, plus a window that doesn't fill the screen |
| Bring a minimized window back | `moveTaskToFront(id, flags)` | `moveTaskToFront(id, flags, options)`, with options that name the window's screen and bounds |
| Open a window in full screen | Full-screen windowing mode in the launch options | Nothing works from the app. The user can press ⤢ in the title bar |

Both forms need the `REORDER_TASKS` permission. The plain `moveTaskToFront` reports no error, but the window stays invisible in a hidden group for minimized
windows.

## How to check

`adb shell dumpsys activity activities` shows both sides for the window's activity:

- `CurrentConfiguration` is ZUI's own state, with `mWindowingMode=freeform`.
- `mLastReportedConfigurations` is what the app was told, sometimes `mWindowingMode=fullscreen`.

A minimized window is listed under a parent named `MinimizedDesk_…`.

## Details

On the 3840 × 2560 screen, the taskbar begins at y = 2410. A window maximized above it should be at
(0, 0)–(3840, 2410). The app was told (0, 98)–(3840, 2508), the same size moved down by 98 pixels.

The reports vary. In another capture, the app was told `freeform`, with bounds that covered the whole screen. So
accept both shapes.

A start in full-screen mode gave a floating window as large as the tablet's screen, with its title bar. On the
monitor, it gave a window of ZUI's default size.

[Samsung DeX](../../android/windows-and-input/empty-window-under-translucent-panel-desktop-mode.md) also turns
full-screen starts into floating windows.

**DeX keeps a maximized window floating inside as well.** On a Samsung SM-S731B, `dumpsys` showed a maximized window
as `freeform`, with bounds as large as the monitor. xp offered Restore because of the bounds, then ignored the click
because `isInMultiWindowMode()` was true. Use the same test for showing the button and for acting on it.

## Tested on

- Comparing the height: a Linux program's Maximize and Restore buttons worked in 3 of 3 rounds.
- Restoring with a screen and bounds: worked for floating windows that were minimized on a monitor. For maximized
  windows the same change was built but not run on the tablet, and neither was the split-screen check.
- 📱 Samsung SM-S731B, DeX on a monitor, 10 December 2026: the state was read once. No change was tested there.
- Portrait and other Lenovo models were not tested.

**Also searched as:** MinimizedDesk · getCurrentWindowMetrics
