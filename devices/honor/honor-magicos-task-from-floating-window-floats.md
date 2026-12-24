---
devices: [YLE-W09, LDY-AN00]
component: MagicOS floating windows
status: workaround-tested
---

# An activity opened from a floating window floats too, even when it asks for full screen, on Honor's MagicOS

▤ Honor YLE-W09 · MagicOS, PC mode and tablet mode<br>
📱 Honor LDY-AN00 · Android 17 (MagicOS 11)

- **Symptom:** your app opens a new full-screen window from a floating one, but the new window floats as well.
- **Cause:** MagicOS gives the new task the floating state of the activity that started it.
- **Fix:** in the app: start the activity from a service. In PC mode that isn't enough for an ordinary window: start the
  window's existing task again instead.
  - **Workarounds for users:** press the square button in Android's title bar.

## What to do

- **Tablet mode and phones:** call `startActivity` on a **service**, not on the floating activity, with
  `FLAG_ACTIVITY_NEW_TASK` and full-screen windowing mode in the launch options.
- **PC mode:** a new task from a service floated too, even with the screen's bounds. What works is to open the window and
  then make its own task full screen.

[An app's own maximize button does nothing](honor-magicos-app-maximize-button-does-nothing.md) has the code for both,
and the way back to a floating window.

## How to check

Run `adb shell dumpsys activity activities` and look at the new task's `mode=`. A floating task says `mode=freeform`.

## Tested on

- ▤ YLE-W09: in tablet mode, a start from the service gave a full-screen window on 10 December 2026. In PC mode it
  didn't. The Android version wasn't noted.
- 📱 LDY-AN00 on 14 December 2026: one round with the start from the service.

**Also searched as:** launch windowing mode · android.activity.windowingMode
