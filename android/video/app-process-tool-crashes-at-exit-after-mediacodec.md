---
devices: [PKM110]
component: Native code in app_process tools that use MediaCodec
status: workaround-tested
---

# A command-line tool that uses MediaCodec crashes every time it exits

📱 OPPO PKM110 · Android 16 (ColorOS 16)

- **Symptom:** a tool started with `app_process`, such as a screen-mirroring helper, encodes video correctly, but
  each session ends with a native crash report.
- **Cause:** a normal exit destroys the C++ libraries' static objects while MediaCodec's binder threads are still
  running. One of them then uses a destroyed mutex, and the process aborts.
- **Fix:** in the tool: finish your own cleanup, then end the process with `_exit()` instead of `exit()`.

## What to do

1. Stop and release the codec, and undo what the tool changed on the device.
2. Flush your output yourself. `_exit()` doesn't.
3. Call `_exit(status)`. From Java this takes a small native function. Whether `Runtime.halt()` avoids the crash
   wasn't checked.

## How to check

Run the tool once, then look for its name in `adb logcat -b crash -d`. The abort is in a binder thread, just when the
tool ends.

## Tested on

- xp's remote screen helper, 29 October 2026. The crash reports came from OPPO's system. With `_exit()`, a test
  session on the PKM110 ended without a crash.
- Other makers' devices weren't compared.

**Also searched as:** `pthread_mutex_lock called on a destroyed mutex` · `app_process crash`
