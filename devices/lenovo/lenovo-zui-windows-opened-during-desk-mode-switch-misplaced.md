---
devices: [TB522FU]
component: ZUI Desk mode, SystemUI's FreeformFallbackTransitionObserver
status: observed
---

# Windows an app opens while ZUI's Desk mode starts come to the front at the wrong size

▤ Lenovo TB522FU · Android 17 (ZUXOS 2.5.10)

- **Symptom:** an app opens a window just as Desk mode is turned on or a monitor is plugged in. The window ignores the position
  and size the app asked for, comes to the front, and stays there even if the app had sent it to the back.
- **Cause:** the desk isn't ready yet. ZUI later moves the window into the desk, gives it the default size and brings it to the
  front.
- **Fix:** partial. In the app: wait before you open windows, then check where each one landed and replace it if it is wrong.
  Replacing worked in a test with a window misplaced on purpose. The wait hasn't been tested with a real switch.

## What to do

1. **Wait.** Watch `zui_ov_desktop_mode` in `Settings.System` and `DisplayListener.onDisplayAdded`. xp waits 2 seconds after the
   setting changes and 5 seconds after a display is added. Both are guesses. No public signal that the desk is ready was
   found.
2. **Check the place against what you asked for,** once after the first layout and again in `onConfigurationChanged`. Don't
   compare with the bounds in `onCreate`: they can be wrong already.
3. **Replace a misplaced window.** Start a new one with the right bounds, and finish the old one only when the new one is in
   place. If you finish it first, it may be the app's last window on that screen, and
   [ZUI ends the whole app](lenovo-zui-desk-mode-closing-last-window-ends-app.md).
4. **Limit the attempts,** for example to 5 in 30 seconds. After another window was moved to the monitor, xp replaced
   its window about six times in 12 seconds and gave up.
5. **For a window that should stay minimized,** call `moveTaskToBack` again when it comes to the front, at most twice.
6. **Take the screen's size from a window that is on that screen.** Right after a restart of such a window, the
   application's `Display.getRealSize` returned 1920 × 1080 for the 3840 × 2560 screen in 3 of 4 runs, so the new bounds were
   wrong too.

## How to check

Look for this line in `adb logcat` after the switch:

```text
FreeformFallbackTransitionObserver: A freeform task(s)=[…] launched outside a desk
```

To test your correction, misplace a window yourself with `adb shell cmd activity task resize <task id> 538 273 3302 2116`.
Changing `zui_ov_desktop_mode` with `adb shell settings put` doesn't reproduce the fault, because it doesn't run the real switch.

## Details

| | Turning Desk mode on, monitor attached | Plugging a monitor in, Desk mode already on |
|---|---|---|
| Windows opened | About 0.4 s after the switch began | About 2 s after the display was added |
| Desk ready | Not recorded | About 3 s after the display was added |
| On the monitor | Moved into the desk about 1.1 s later: default size, in front | Also moved into the desk later and brought to the front |
| On the tablet | Moved into the desk about 0.5 s later: default size, 2764 × 1843, centred, in the end behind other windows | Opened in the desk, but at the default size, centred and in front |

## Tested on

- The fault: two copies of xp, on 27 and 28 November 2026. The windows were small, empty helper windows. Ordinary windows
  weren't checked.
- Replacing: on the tablet's screen, with the command above. The new window landed in the right place at the first attempt.
- A real switch or a real plug-in with the final version wasn't tested.

**Also searched as:** setLaunchBounds · `ENTER_PC_MODE` · desktop mode
