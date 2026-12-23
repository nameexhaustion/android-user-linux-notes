---
component: Remote-control tools that inject Home and Recents on a chosen display
status: observed
---

# Home sent to a second screen opens the launcher on the built-in screen

Any device · seen with Android's simulated second display

- **Symptom:** a remote-control tool shows a second screen. You press Home there, and the phone's own screen goes home
  instead.
- **Cause:** a display without a launcher can't show Home. Android then uses the default display, even though the key
  was sent with the other display's number.
- **Fix:** in the tool: before you inject Home or Recents, check that the display has a launcher, and drop the key if
  it hasn't.

## What to do

1. Ask the window manager with the hidden call `IWindowManager.shouldShowSystemDecors(displayId)`. A tool that runs as
   adb's shell user can do this.
2. If it answers false, don't inject `KEYCODE_HOME` or `KEYCODE_APP_SWITCH`. Tell the user why.
3. Back and ordinary keys are fine. With `KeyEvent.setDisplayId` they stay on the chosen display.

Displays without a launcher include Android's simulated displays and many monitors.

## How to check

Turn on a simulated second display, open an app on it with `adb shell am start --display <id>`, and inject Home for
that display. Watch which screen changes with `adb shell dumpsys activity activities`.

To remove the simulated display, use `adb shell settings delete global overlay_display_devices`. Setting it to an
empty string fails with "Bad arguments".

## Tested on

- xp's remote screen, November 2026. The phone tested that day was a 📱 OPPO CPH2343 with Android 13. The note about
  Home doesn't name it.
- On that phone an injected tap and Back acted only on the simulated display.
- On Lenovo's ZUI, Recents can open on the wrong screen [for another
  reason](../../devices/lenovo/lenovo-zui-recents-key-opens-on-monitor.md).
