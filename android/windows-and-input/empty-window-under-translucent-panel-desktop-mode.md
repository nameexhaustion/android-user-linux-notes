---
devices: [SM-S731B, TB522FU, YLE-W09]
component: desktop windowing in Samsung DeX, Lenovo's ZUI and Honor's MagicOS
status: workaround-tested
---

# An empty window with a title bar appears under an app's panel in desktop mode

📱 Samsung SM-S731B · Android 17 (One UI 9), DeX on a monitor<br>
▤ Lenovo TB522FU · Android 17 (ZUXOS 2.5), Desk mode and a monitor<br>
▤ Honor YLE-W09 · MagicOS, desktop mode

- **Symptom:** you open an app's translucent panel, such as a launcher or window switcher. An empty window
  with a title bar appears underneath it, in the middle of the screen. On the Honor, one flashed when a notification
  was tapped.
- **Cause:** the panel is a separate overlay window, and the activity that opened it is empty. Desktop mode
  ignores that activity's request for full screen and gives it a floating window of its own.
- **Fix:** in the app: show the panel without an activity in desktop mode.

![A desktop with a translucent panel along the bottom. Opened from an activity, an empty white window with a title bar lies under the panel. Opened without one, there is only the panel.](assets/empty-window-under-panel.svg)

*Drawn from measured values: the empty window's size and place in DeX. The panel, the wallpaper and the
window's white are invented.*

## What to do

**Open the panel without an activity.** Create the overlay with a window context for the target display
(`createWindowContext` with `TYPE_APPLICATION_OVERLAY`), from a service or from an activity with no display of
its own that finishes at once. The app needs the permission to draw over other apps. Close the panel yourself
when the session ends, since no activity does it for you.

Decide this for the display the panel opens on, not for the device:

- **DeX on a monitor:** `Display.toString()` contains `FLAG_EXTERNAL_DEX_HOSTING`. The phone's own display
  doesn't have it.
- **ZUI Desk mode:** the system setting `zui_ov_desktop_mode` is 1. A monitor on ZUI is a desktop too when
  this setting is off.

**If another app's activity starts in your full-screen task,** pass the full-screen windowing mode again with
that start. On the TB522FU's monitor, a start that named only the display turned the task into a floating
window. This change was built but not tried.

**If a notification flashes the empty window,** its tap probably goes through a translucent helper activity. Point the
notification's `PendingIntent` at the activity that should come to the front. Keep the helper only for notifications
that have no window to show.

On the TB522FU, none of these removed the empty window:

- making the activity non-resizable, or giving it a floating-window theme;
- sending its task to the back;
- `setVisible(false)`;
- `requestFullscreenMode`, which the system refused.

## How to check

With the panel open, run `adb shell dumpsys activity activities` and look for a second task of your app with
`mode=freeform`. In DeX, `adb shell dumpsys SurfaceFlinger` also listed a `Freeform Outline` layer for it.

## Details

- **DeX:** on a 1920 × 1080 monitor the empty window was 1038 × 702 pixels at (441, 120), DeX's default place.
  The same start on the phone's own screen gave an ordinary full-screen task.
- **ZUI with a monitor, Desk mode off:** the window appeared while switching from one copy of the app to
  another in the panel. It had the first copy's name in its title bar, and stayed until the second copy's
  panel closed.

## Tested on

- xp, and on the TB522FU also a small test app.
- Without an activity, no empty window was left on the SM-S731B's monitor or in the TB522FU's Desk mode.
- On the YLE-W09, 21 December 2026, one tap each: a notification that named its window brought it forward without a
  flash. One that named none flashed an empty window and brought nothing forward. The app's build wasn't noted, so the
  first tap may have used the helper too. Leaving the helper out wasn't tested on its own.
- DeX on a device's own screen was not checked.

**Also searched as:** blank window · handleFreeformTaskPlacement · notification tap flashes
