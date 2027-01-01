---
devices: [PKM110]
component: Android's phantom process limit (ActivityManager)
status: observed
---

# Programs started by an Android app die with SIGKILL and leave no crash dump: the 32-process phantom limit

📱 OPPO PKM110 · Android 16 (ColorOS 16) · Dimensity 8350 · Mali-G615

- **Symptom:** a browser or a whole Linux desktop running inside an app disappears at once. There is
  no crash dump, because the processes are killed with SIGKILL.
- **Cause:** since Android 12, the system allows 32 child processes for all apps together. It calls them
  phantom processes, and kills the surplus.
- **Fix:** in the app: on Android 14 and later, ask the user to turn on **Disable child process restrictions**.
  On Android 12L and 13, turn the limit off with the setting below, once the user has granted
  `WRITE_SECURE_SETTINGS` over adb. No before-and-after trial was recorded.
  - **Workarounds for users:** turn it off once, with a developer option on Android 14 and later, or with one adb command
    on Android 12L and 13.

## What to do

If you develop such an app:

- **On Android 12L and 13, write `settings_enable_monitor_phantom_procs` from the app** (`false`, as in the
  command below) if the user has granted `WRITE_SECURE_SETTINGS` once with `adb shell pm grant <package>
  android.permission.WRITE_SECURE_SETTINGS`.
- **Don't write it on Android 14 and later.** Once written, the setting overrides the developer option, so the
  switch does nothing, even if the user changes it later. If your app wrote `false` there before, remove it,
  but only a value your app recorded writing.
- **Detaching doesn't help.** A double fork or `setsid` leaves the child in the app's cgroup, and that is
  where Android counts.
- **These don't count:** threads, and services that Android starts itself in a process of their own
  (`android:process` in the manifest).
- **Warn early.** Count your own processes in `/proc`. Other apps' processes also count towards the 32,
  but you can't see them.

If you use one:

- **Android 14 and later:** turn on **Disable child process restrictions** in Developer options.
- **Android 12L and 13, with adb:**

  ```sh
  adb shell settings put global settings_enable_monitor_phantom_procs false
  ```

  Android reads the setting each time, so no restart is needed. Use `true` to turn the limit back on.
- **Android 14 and later, if the switch has no effect:** an app or an adb command may have written the setting.
  This should remove it (not tested). The limit comes back if the switch is off.

  ```sh
  adb shell settings delete global settings_enable_monitor_phantom_procs
  ```

- **Android 12:** only a limit in `device_config` exists, and Google Play Services resets it unless you
  stop the syncing. [Phantom, cached and empty processes](https://github.com/agnostic-apollo/Android-Docs/blob/master/en/docs/apps/processes/phantom-cached-and-empty-processes.md)
  has the commands.

## How to check

```sh
adb logcat -d -b events | grep am_kill
```

The reason given is `Trimming phantom processes`.

To read whether the limit is on, look at the setting first and then at the property. The developer
option writes only the property, and the setting wins if both exist. With neither, the limit is on.

```sh
adb shell settings get global settings_enable_monitor_phantom_procs
adb shell getprop persist.sys.fflag.override.settings_enable_monitor_phantom_procs
```

## Details

**What it looked like.** Chrome for Linux with several tabs ran about 29 processes. With a desktop
session beside it, Android killed all of Chrome, and the desktop with Firefox two and a half minutes later.

**Which processes go first.** Android sorts them by how important their app is at that moment, and kills
those of the least important app first. Within one level, the oldest go first. Trimming follows a scan
that Android runs now and then, so processes that live for milliseconds are rarely seen.

**A second rule** stops child processes that use much CPU, together with their siblings and the app. It
is checked every five minutes, and only for apps in the background without a foreground service. The same
setting turns it off. A foreground service doesn't protect against the limit of 32.

## Tested on

- 📱 OPPO PKM110, on 5 October 2026, with Linux programs started by xp.
- The rules come from Android's source, read in September 2026. The limit was on by default on the PKM110
  and on an OPPO CPH2343 with Android 13.
- xp writes the same setting as the command above on Android 13. Since December 2026 it leaves Android 14 and
  later to the developer option. Neither was checked for its effect on a device.

## References

- Android's source: [PhantomProcessList.java](https://github.com/aosp-mirror/platform_frameworks_base/blob/main/services/core/java/com/android/server/am/PhantomProcessList.java)
  and [FeatureFlagUtils.java](https://github.com/aosp-mirror/platform_frameworks_base/blob/main/core/java/android/util/FeatureFlagUtils.java).
- Google's issue [205156966](https://issuetracker.google.com/issues/205156966), which led to the switch, and
  Termux's issue [2366](https://github.com/termux/termux-app/issues/2366).
- [Android 17's memory limit](app-and-child-processes-killed-memory-limiter-android-17.md) also kills an app's programs.

**Also searched as:** signal 9 · `max_phantom_processes` · `Process completed (signal 9)`
