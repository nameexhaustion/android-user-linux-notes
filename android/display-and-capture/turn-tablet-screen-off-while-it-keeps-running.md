---
devices: [TB336FU]
component: The panel's power over adb
status: observed
---

# Turn a tablet's own screen off while it keeps running, without the backlight staying on

▤ Lenovo TB336FU · Android 15 (ZUI 17)

- **Symptom:** you want the built-in screen dark while a monitor, a remote viewer or a long job goes on. The power key
  puts the device to sleep. The method known from scrcpy left this tablet's backlight on.
- **Cause:** that method only tells Android's compositor (SurfaceFlinger) to switch the panel's mode. The part of
  Android that manages the screen's power doesn't know about it.
- **Fix:** on Android 15 and later: `adb shell cmd display power-off <display id>`.

## What to do

1. Find the built-in screen's number. It is usually 0. `adb shell cmd display get-displays` lists them.
2. Run `adb shell cmd display power-off 0`. It prints nothing when it worked.
3. To turn the screen on again, press the power key twice: once for sleep, once to wake.

**Keep the device awake,** or its sleep timer ends your job as usual. In a helper app, hold a wake lock of the type
`SCREEN_BRIGHT_WAKE_LOCK`. A dim one isn't enough: when Android dims the screen, it switches the panel on again. A
brightness change can do the same.

An ordinary app can't turn the panel off. The command needs adb's shell user.

**Before Android 15** the command doesn't exist. `SurfaceControl.setDisplayPowerMode`, called by a shell process, is
what remains. If the backlight stays on, lower the brightness first.

## How to check

Look at the screen in a dark room. `adb shell dumpsys display` shows what Android believes, not whether the backlight
is on.

## Tested on

- xp's "Blank screen" on the TB336FU, 28 October 2026. The compositor's method left the backlight on, and `power-off`
  turned it off.
- The advice on the wake lock was built, not tried.
- scrcpy itself wasn't run. Newer versions may use another method.

**Also searched as:** scrcpy --turn-screen-off
