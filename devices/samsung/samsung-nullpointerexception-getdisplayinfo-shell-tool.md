---
devices: [SM-S731B]
component: Samsung's CompatSandbox in DisplayManagerGlobal.getDisplayInfo
status: workaround-tested
---

# Screen mirroring over adb stays black on Samsung: NullPointerException in ActivityThread.getConfiguration

📱 Samsung SM-S731B · Android 17 (One UI 9)

- **Symptom:** a tool started with `app_process` from the adb shell can't read the display. A screen viewer built
  that way stays black, and its log repeats a `NullPointerException`.
- **Cause:** Samsung added a step to `getDisplayInfo` that asks the process for its configuration. A process
  started from the shell isn't a complete app and has none.
- **Fix:** in the tool: give its `ActivityThread` a `ConfigurationController` before the first display call.
  - **Workarounds for users:** update the tool. scrcpy's current source has this fix.

## What to do

If you write such a tool and create an `ActivityThread` by reflection, on Android 12 and later:

1. Create an `android.app.ConfigurationController` for that thread, by reflection.
2. Give it an empty but non-null `Configuration`.
3. Store it in the thread's `mConfigurationController` field.

scrcpy does this in `fillConfigurationController()` in
[Workarounds.java](https://github.com/Genymobile/scrcpy/blob/master/server/src/main/java/com/genymobile/scrcpy/Workarounds.java).

If you use scrcpy, update it. Its current source has this fix.

## How to check

The stack trace has these two methods, the second calling the first:

```text
android.app.ActivityThread.getConfiguration
com.samsung.android.core.CompatSandbox.applyDisplaySandboxingIfNeeded
```

If the trace names the video encoder instead, look for another cause. Here the encoder had started normally and
received no pictures.

## Details

| | Without the controller | With it |
|---|---|---|
| Display information | An exception at every call, tried again every 2 s | Correct |
| Video | 0 frames | 1072 × 2336 HEVC, 43 frames in 10.7 s of a still screen, none lost |

`ActivityThread.getConfiguration()` reads the controller without a null check in Android's public source too.
What differs is Samsung's call to it from the display code.

## Tested on

- SM-S731B on 26 and 27 November 2026, with the remote viewer of xp.
- scrcpy itself wasn't run. Its source was read on 22 December 2026, and which release first had the fix wasn't
  looked up. The Samsung devices in scrcpy's report are other models, just updated to Android 14.

## References

- [scrcpy issue 4467](https://github.com/Genymobile/scrcpy/issues/4467), closed: the same fault and its cause

**Also searched as:** black screen · Galaxy S25 FE
