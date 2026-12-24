---
devices: [SM-S731B]
component: Android's desktop windowing, seen in Samsung DeX
status: workaround-tested
---

# A window jumps to another place in DeX when its app brings it to the front

📱 Samsung SM-S731B · Android 17 (One UI 9), DeX on a monitor

- **Symptom:** you tap an app's shortcut to bring back its open window. The window moves, often to the
  bottom right quarter of the monitor. A minimized window can come back in the wrong place too.
- **Cause:** the shortcut opens an invisible helper activity of the same app. Desktop mode gives that helper a
  window of its own, and then places the real window as if it were a second one.
- **Fix:** in the app: keep the helper out of desktop windowing, and let it finish before the window is
  raised.

![A desktop with one window. The app asked for a place at the top left, and the window landed at the bottom right.](assets/dex-raised-window-jumps.svg)

*Drawn from the measured position asked for and the one the window got. The app and the desktop are invented.*

## What to do

This applies to an app that raises its own task with `moveTaskToFront`, from an activity that only passes
the tap on.

1. **Make the helper exempt.** Give it a translucent theme with `windowIsFloating` set to true and
   `backgroundDimEnabled` set to false, and keep it alone in its task. The app also needs the permission to draw
   over other apps.
2. **Let taps through.** Set `FLAG_NOT_TOUCHABLE` on its window. The exempt helper covers the whole desktop
   until it finishes.
3. **Finish first, then raise.** Call `finishAndRemoveTask()`, and raise the window about 100 ms after the
   helper's `onDestroy`. Add a time limit, because `onDestroy` can come late. The tested app used 1.5 s.

Step 3 alone fixes a window that is still open. A minimized one needs step 1 as well.

Don't use a `NoDisplay` theme for the helper. Desktop mode doesn't exempt it.

## How to check

Read `adb logcat` while you tap the shortcut:

| Message | Meaning |
|---|---|
| `Not using remembered bounds for task#… because another instance of the same package (…) is active` | The fault: the helper counts as a second window |
| `activity exempt from desktop, launching in fullscreen` | The helper is exempt, as it should be |

## Details

- **Open window:** the app asked for the rectangle (186, 52)–(1459, 901) on a 1920 × 1080 monitor. The system
  put the window at (882, 322)–(1920, 1024).
- **Minimized window:** the system remembers one position per app, not per window. The helper's own window,
  at (441, 120)–(1479, 822), replaced the remembered one about 35 ms after it opened. The position that the app
  asked for was overridden.
- **With the fix:** a minimized Chrome window came back where it had been, at (86, 49)–(1603, 951).

The same app's window switcher raised windows without a helper activity, and they stayed in place.

## Tested on

- SM-S731B, December 2026, with xp.
- Not checked: a shortcut for an app with no open window, and other desktop modes.
- The messages come from Android's window shell, so other devices with Android's desktop windowing may do the
  same. The public source of Android 16 QPR2 has the exemption, but the message about remembered bounds wasn't
  found in the files read there on 22 December 2026.

## References

- Android 16 QPR2: [DesktopModeCompatPolicy](https://android.googlesource.com/platform/frameworks/base/+/refs/heads/android16-qpr2-release/core/java/com/android/internal/policy/DesktopModeCompatPolicy.java),
  the rule for exempt activities. On the phone the rule also asked for `windowIsFloating`.

**Also searched as:** DesktopTasksController · DesktopModeLaunchParamsModifier · trampoline activity · cascade · freeform · Galaxy S25 FE
