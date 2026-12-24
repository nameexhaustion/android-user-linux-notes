---
component: WindowManager.LayoutParams.preferredDisplayModeId on an external display
status: observed
---

# A monitor goes black for a moment whenever an app starts or stops drawing

Android tablet with an external monitor

- **Symptom:** an app's window is on an external monitor. Each time something in it begins or stops moving, the whole
  monitor goes blank for a moment.
- **Cause:** the app sets `preferredDisplayModeId` to get a high refresh rate while it draws and a low one when idle.
  A tablet's own screen switches smoothly. A monitor has to set up its signal again each time.
- **Fix:** in the app: set the preference only for windows on the built-in screen. Built; no test was recorded.
  - **Workarounds for users:** move that app's window to the tablet's screen.

![Four numbered frames of a monitor with a web page. The whole monitor is black in frame 2, when scrolling starts, and in frame 4, when it ends.](assets/monitor-black-on-mode-change.svg)

*Illustration with an invented page. How long the monitor stayed black was not recorded.*

## What to do

1. Before you set `preferredDisplayModeId`, check that the window is on the built-in screen:
   `getDisplay().getDisplayId() == Display.DEFAULT_DISPLAY`. Otherwise set it to 0.
2. Check again when the window moves to another screen. An activity that handles configuration changes itself isn't
   recreated, so do it in `onConfigurationChanged`.
3. Never carry a mode's number from one screen to another. The numbers belong to one display, and the same number
   may mean another resolution on the next.

On Honor tablets, a request on the *tablet's* screen can switch the monitor too. See
[a USB-C monitor flashes black](../../devices/honor/honor-magicos-switches-monitor-refresh-rate.md).

## How to check

`adb shell dumpsys SurfaceFlinger --displays` shows the active mode of each screen. With this fault, the monitor's
mode changes at the moment it goes black.

## Tested on

- A tablet with a monitor, running xp, on 19 October 2026. Neither model was recorded.

**Also searched as:** modeset · flicker · Display.Mode
