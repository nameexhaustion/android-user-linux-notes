---
devices: [TB522FU]
component: ZUI's two-finger gesture in system_server
status: observed
---

# Android restarts after a two-finger touch while a monitor is connected

▤ Lenovo TB522FU · Android 16 (ZUXOS 2.0)

- **Symptom:** with a monitor connected, you touch the screen with two fingers and Android's system restarts.
  Every app closes.
- **Cause:** ZUI's own two-finger gesture looked up a display that no longer existed. The error wasn't caught, so
  it ended `system_server`, the process that runs most of Android.
- **Fix:** none known.
  - **Workarounds for users:** save your work before you connect or disconnect a monitor.

## What to do

- **Save your work** before you connect or disconnect a monitor, or start or stop a screen mirror.
- **If you use wireless debugging,** look up the new port afterwards. It changes with the restart.

## How to check

```sh
adb shell dumpsys dropbox --print system_server_crash
```

This fault shows as `InvalidDisplayException: Display#<number> could not be found`, with
`GlobalTouchInputReceiver.parseTwoFingersLongDownGesture` further down.

## Tested on

- Seen once, on 25 November 2026, on system build 15.026.260825C with an HDMI monitor.
- Where the missing display came from isn't known. It may have been the monitor before it reconnected, or a
  virtual display that an app had released.

**Also searched as:** soft reboot
