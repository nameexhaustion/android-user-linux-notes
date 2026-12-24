---
devices: [YLE-W09]
component: MagicOS Developer options
status: observed
---

# MagicOS has no "Disable adb authorisation timeout", so Android can ask again about a computer you always allowed

▤ Honor YLE-W09 · Android 17 (MagicOS 11.0.0.108)

- **Symptom:** you want Android to stop asking about a computer that you already allowed for good, but Developer
  options has no **Disable adb authorisation timeout**. Only **Revoke USB debugging authorisations** is there.
- **Cause:** Honor left the switch out. The setting behind it still exists. Android forgets a computer that hasn't
  connected for seven days, unless that setting is 0.
- **Fix:** none known.
  - **Workarounds for users:** run `adb shell settings put global adb_allowed_connection_time 0`.

## What to do

1. Look at the setting first, because it may be 0 already. It was on this tablet, and why isn't known.

   ```sh
   adb shell settings get global adb_allowed_connection_time
   ```

2. If it prints `null` or another number, set it:

   ```sh
   adb shell settings put global adb_allowed_connection_time 0
   ```

3. To return to Android's seven days, set it to `604800000`, which is in milliseconds.

With 0, a computer that you allowed keeps its access until you revoke it. Use **Revoke USB debugging
authorisations** when you give a computer away.

## Details

Android 16's
[`AdbDebuggingManager`](https://android.googlesource.com/platform/frameworks/base/+/refs/heads/android16-release/services/core/java/com/android/server/adb/AdbDebuggingManager.java)
accepts a known computer if the setting is 0, or if its last connection is more recent than the time in the
setting. This was checked on 22 December 2026.

## Tested on

- ▤ YLE-W09 on 3 December 2026: all of Developer options was read from top to bottom. `dumpsys adb` looks
  the same as in Android's own version.
- Nobody waited seven days to see an authorisation expire, with or without the setting.

**Also searched as:** Disable adb authorization timeout · Allow USB debugging · Always allow from this computer · unauthorized · MagicPad 4
