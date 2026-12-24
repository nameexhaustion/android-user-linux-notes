---
component: "Android window focus with several displays"
status: observed
---

# A window on a monitor still says it has the focus while you use another app on the tablet

Android 10 and later · a tablet or phone with a second display

- **Symptom:** an app on the monitor goes on acting as if you were working in it. In xp, its row of extra keys stayed
  open over another app on the tablet.
- **Cause:** Android has one focused window on each display. When you change to an app on another display, the first
  window keeps its focus, and `onWindowFocusChanged(false)` doesn't come.
- **Fix:** in the app: treat a window as active only if it has the focus and its activity is the top resumed one.

## What to do

1. Override `Activity.onTopResumedActivityChanged(boolean)` (Android 10 and later) and store the value. Only one
   activity on the whole device is the top resumed one.
2. Combine it with `hasWindowFocus()`. Use the result for anything that should follow the user: shared clipboards,
   overlays, microphone or keyboard capture.

A key that is down during the change needs care of its own. See
[a held key keeps repeating](held-key-repeats-after-switching-to-app-on-other-display.md).

## How to check

`adb shell dumpsys window | grep mCurrentFocus` prints one line for each display. Two lines with different apps are
normal.

## Tested on

- A tablet with a monitor, running xp, on 16 October 2026. The models and a test after the change weren't recorded.

**Also searched as:** multi-display focus
