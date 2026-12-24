---
devices: [TB710FU]
component: "ZUI split-screen picker, com.lenovo.screensplit"
status: workaround-tested
---

# Lenovo's ZUI can't put two windows of the same app side by side in split screen

▤ Lenovo TB710FU · Android 16 (ZUXOS 1.5)

- **Symptom:** one window of an app is in one half. In the list for the other half, the same app appears once, and
  tapping it does nothing.
- **Cause:** ZUI's list has one entry per app, not per window. It ignores an app that already has a window on the
  screen. The Split screen command in the recent apps view opens the same list.
- **Fix:** in the app: show your own list of windows, and start the chosen one with `FLAG_ACTIVITY_LAUNCH_ADJACENT`.

## What to do

1. Open the list as an activity in the task of the window the user is in, so that it appears in that half.
2. From that activity, start the chosen window's own intent and add `FLAG_ACTIVITY_LAUNCH_ADJACENT` and
   `FLAG_ACTIVITY_NEW_TASK`.

- **Use the intent of the activity that shows the window.** Android moves an existing task only if that very activity
  is in it. The intent of a launcher activity that has since finished opened a new task instead.
- **Start it from inside the split.** The same start from adb opened the window in full screen.

With a window on a monitor, ZUI [ignores the flag](lenovo-zui-split-screen-opens-on-same-side.md).

## How to check

`adb shell dumpsys activity activities` lists both tasks and their bounds. Each must cover one half.

## Tested on

- Two terminal windows of xp on the TB710FU, on 4 October 2026. The second one moved into the other half and took
  typing.
- Starting from a window in full screen, with no split yet, wasn't tested. Neither were other makers' split screens.

**Also searched as:** multi-instance · getReusableTask · two windows of one app
