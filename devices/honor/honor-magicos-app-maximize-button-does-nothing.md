---
devices: [YLE-W09, LDY-AN00]
component: MagicOS floating windows, Activity.requestFullscreenMode
status: workaround-tested
---

# An app's own maximize button does nothing in a floating window on Honor's MagicOS

▤ Honor YLE-W09 · MagicOS, PC mode and tablet mode<br>
📱 Honor LDY-AN00 · Android 17 (MagicOS 11)

- **Symptom:** an app in a floating window asks Android for full screen, and the window stays as it is.
  `requestFullscreenMode` fails with `Fullscreen request denied by system policy.` The square button in Android's title
  bar works.
- **Cause:** MagicOS manages floating windows in its own way, not as Android's desktop mode does, and refuses the
  official request for them.
- **Fix:** in the app: after the refusal, start an activity from a **service** in full-screen windowing mode. In PC mode
  that must be the window's own task, in tablet mode and on phones a new one.
  - **Workarounds for users:** press the square button in Android's title bar.

## What to do

1. Call `requestFullscreenMode(FULLSCREEN_MODE_REQUEST_ENTER, …)` with a callback, and go on in `onError`. Without a
   callback the refusal goes unnoticed. The request needs Android 14; before that, go straight to step 2.
2. Save the floating window's bounds and its display, for the way back.
3. Find out the mode: PC mode is on when the global setting
   [`is_hn_desktop_mode`](honor-magicos-detect-pc-and-projection-mode.md) is exactly 1. Phones don't have the setting, so
   treat a missing value as "not PC mode".
4. Make the window full screen in the way that fits the mode:

| Mode | What makes the window full screen |
|---|---|
| Tablet mode, phones | Start a **new task** from a service on the same display, in full-screen windowing mode. Move the content there and close the floating one |
| PC mode | Start the window's **own task** again from a service, with the flags below and full-screen windowing mode. It becomes full screen in place |

**For PC mode,** give each window's intent its own data URI when you first open it, and use the same intent again here.
Android finds the existing task by it. Leave out `FLAG_ACTIVITY_MULTIPLE_TASK`, which would make a second task.

```java
intent.addFlags(Intent.FLAG_ACTIVITY_NEW_TASK
        | Intent.FLAG_ACTIVITY_NEW_DOCUMENT
        | Intent.FLAG_ACTIVITY_REORDER_TO_FRONT);
Bundle options = ActivityOptions.makeBasic().setLaunchDisplayId(displayId).toBundle();
options.putInt("android.activity.windowingMode", 1); // full screen
service.startActivity(intent, options);
```

No launch bounds are needed. The windowing mode has no public setter in `ActivityOptions`. The key in the bundle is
internal to Android and may change.

**To restore the floating window,** in both modes, open a new task with windowing mode 5 (freeform) and
`setLaunchBounds` with the saved bounds, move the content there and close the full-screen one. Starting the same task again in
floating mode left it where it was. Use the saved bounds only if the display's size, density and rotation are
still the same. They may reach past the edge of the screen: MagicOS draws floating windows smaller than their bounds.

The refusal comes after a delay. Before you act on it, check that the window still has the focus and is still on the same
display. Catch exceptions from `startActivity`, because the display may be gone by then.

If your app shows Linux windows, a refused request can also leave
[black strips at the window's edge](honor-magicos-refused-maximize-black-strips.md).

## How to check

Run `adb shell dumpsys activity activities` before and after, and compare the task's `mode=` and its bounds. A
floating task says `mode=freeform`. In PC mode the task's number stays the same.

## Details

**What left the window floating in PC mode:** a new task from the floating activity, a new task from a service, the same
with the screen's bounds, and a floating task as large as the screen.

**What the square button does** isn't open to apps: it uses a system transition that needs a permission only system
apps can have. Honor's partner functions, such as `maximizeTask`, did nothing for an ordinary app.

## Tested on

- ▤ YLE-W09: in tablet mode on 10 December 2026, a window went to 3000 × 1920 and back to its exact old bounds. In
  PC mode on 14 December, 4 of 4 rounds worked. In an earlier try the full-screen picture matched the square button's at all 9
  points compared. The Android version wasn't noted.
- About 56 dark pixels remained at the bottom of the full-screen window in PC mode; why is unknown. The gesture bar
  [reserves as much](honor-magicos-detect-pc-and-projection-mode.md#details).
- 📱 LDY-AN00 on 14 December 2026: one round of full screen and back, with a new task from the service.
- An earlier try in PC mode with `FLAG_ACTIVITY_REORDER_TO_FRONT` reported full screen but showed scaled
  contents surrounded by black. What differed is unknown.
- ▤ Lenovo's ZUI [refuses the same request](../lenovo/lenovo-zui-refuses-full-screen-from-floating-window.md) with Desk
  mode off. A new full-screen task works there.

**Also searched as:** maximize does nothing · maximise · unmaximize · restore button · toggle full screen
