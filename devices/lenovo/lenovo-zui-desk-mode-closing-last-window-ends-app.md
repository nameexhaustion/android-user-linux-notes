---
devices: [TB522FU]
component: ZUI Desk mode, task removal
status: workaround-tested
---

# Closing an app's last window on one screen ends the whole app in ZUI's Desk mode

▤ Lenovo TB522FU · Android 17 (ZUXOS 2.5.10)

- **Symptom:** you press ✕ on the only window an app has on the monitor, and its windows on the tablet disappear too,
  with everything the app was running. The same happens the other way round, and sometimes when you unplug the monitor.
- **Cause:** when Desk mode removes an app's last window on a screen, ZUI ends all of the app's processes. It doesn't look at
  windows on other screens, or at foreground services.
- **Fix:** in the app: keep one hidden window of the app on each screen, so that ZUI never sees the last one close.
  - **Workarounds for users:** close the window from the app itself, or keep a second window of the app on that screen. Bring the app's
    windows back to the tablet before you unplug the monitor.

An extended monitor always gets Desk mode's windows on this version, even while Desk mode is off on the tablet. The older
ZUI on the TB710FU doesn't do that.

## What to do

ZUI's code skips the kill when another task with the same app UID is on the same screen. It doesn't check whether that task
is visible, minimized or listed in Recents. A hidden window therefore works, as xp does it:

1. While Desk mode is on (`zui_ov_desktop_mode` in `Settings.System` is 1), start one small, translucent, empty activity on
   each screen. An extended monitor probably needs it with Desk mode off too, which wasn't tested. Give it a `taskAffinity` of its own, `documentLaunchMode="always"` and `excludeFromRecents="true"`.
2. Give each one different intent data. ZUI closes a second task with the same intent on a screen as a duplicate.
3. On a monitor, minimize it after launch with `moveTaskToBack`. ZUI refuses that right after the activity resumes, so try again
   after 400 ms.
4. On the tablet, park it at the corner of the screen instead. A minimized one is removed from there, because it isn't in Recents.
   ZUI keeps such a window at least 550 × 550 pixels and partly on screen, so an empty corner of about 120 × 230 pixels remains.
5. Leave these windows out of the app's own window list, focus handling and "last window closed" logic.
6. Remove the one on the monitor once the app's real windows have left it. If it is still there when the monitor is unplugged,
   ZUI can end the app.

**Cost:** each parked window counts toward the desk's limit, 10 windows by default, so ZUI may minimize the oldest window sooner.

## How to check

`adb shell dumpsys activity exit-info <package>` shows the description `zui-desktopmode-kill-associated-process` with the subreason
`REMOVE TASK`, for ✕ and for an unplugged monitor.

## Details

Chrome, with one window on each screen, was ended in the same way as xp. With Desk mode off, ✕ on the tablet closed only its own
window.

Unplugging is less predictable. Two copies of xp each had only a hidden window left on the monitor. One was ended 18 ms after
that window was removed, and its windows on the tablet disappeared about 0.3 s later. The other lost only the hidden window.
Why ZUI treated them differently is unknown.

## Tested on

- ✕ with xp and with Chrome, with Desk mode on and a monitor extended. With a hidden window on each screen, xp kept running.
- The hidden window on the tablet without a monitor, and its removal before an unplug, were built but not tried on a device.
- Sliding a card away in Recents [ends the app too](lenovo-zui-recents-swipe-ends-whole-app.md), and a hidden window doesn't prevent that.

**Also searched as:** onTaskRemoved · HDMI · unplug monitor · app closes
