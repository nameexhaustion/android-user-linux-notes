---
devices: [YLE-W09, LDY-AN00]
component: MagicOS floating windows
status: workaround-tested
---

# An activity opened from a floating window floats too, even when it asks for full screen, on Honor's MagicOS

▤ Honor YLE-W09 · MagicOS, PC mode and tablet mode<br>
📱 Honor LDY-AN00 · Android 17 (MagicOS 11)

- **Symptom:** your app opens a new full-screen window from a floating one, but the new window floats as well.
  `requestFullscreenMode` fails with `Fullscreen request denied by system policy.`
- **Cause:** MagicOS gives the new task the floating state of the activity that started it. It refuses the
  official request because it doesn't manage floating windows the way Android's own desktop mode does.
- **Fix:** in the app: start the activity from a service. In PC mode, start the window's existing task again
  instead.
  - **Workarounds for users:** press the square button in Android's title bar.

## What to do

First find out which mode the tablet is in: PC mode is on when the global setting
[`is_hn_desktop_mode`](honor-magicos-detect-pc-and-projection-mode.md) is exactly 1. Phones don't have the
setting, so treat a missing value as "not PC mode".

| Mode | What makes the window full screen |
|---|---|
| Tablet mode, phones | Start a new task from a **service** on the same display, with full-screen windowing mode, and move the content there |
| PC mode | Start the window's **own task** again from a service, with the flags below and full-screen windowing mode. It becomes full screen in place |

For PC mode, use the same document intent that opened the window, with these flags. Leave out
`FLAG_ACTIVITY_MULTIPLE_TASK`, which would make a second task.

```java
intent.addFlags(Intent.FLAG_ACTIVITY_NEW_TASK
        | Intent.FLAG_ACTIVITY_NEW_DOCUMENT
        | Intent.FLAG_ACTIVITY_REORDER_TO_FRONT);
Bundle options = ActivityOptions.makeBasic().setLaunchDisplayId(displayId).toBundle();
options.putInt("android.activity.windowingMode", 1); // full screen
service.startActivity(intent, options);
```

The windowing mode has no public setter in `ActivityOptions`. The key in the bundle is internal to Android and
may change.

**To go back to a floating window,** open a new floating task with the old bounds. Starting the same task again in
floating mode left it where it was.

If your app shows Linux windows, a refused request can also leave
[black strips at the window's edge](honor-magicos-refused-maximize-black-strips.md).

## How to check

Run `adb shell dumpsys activity activities` before and after, and compare the task's `mode=` and its bounds. A
floating task says `mode=freeform`.

## Details

These attempts left the window floating in PC mode: a new task from the floating activity, a new task from a
service, the same with the screen's bounds, and a floating task as large as the screen.

Android's own square button uses a system transition that needs a permission only system apps can have. Honor's
partner functions, such as `maximizeTask`, also did nothing for an ordinary app.

## Tested on

- ▤ YLE-W09: in tablet mode on 10 December 2026, a window went to 3000 × 1920 and back to its exact old bounds. In
  PC mode on 14 December, 4 of 4 rounds worked. The Android version wasn't noted. About 56 dark pixels remained at
  the bottom of the full-screen window; why is unknown.
- 📱 LDY-AN00 on 14 December 2026: one round of full screen and back, with the service start.
- An earlier try in PC mode with `FLAG_ACTIVITY_REORDER_TO_FRONT` reported full screen but showed scaled
  contents surrounded by black. What differed is unknown.

**Also searched as:** maximize does nothing · launch windowing mode
