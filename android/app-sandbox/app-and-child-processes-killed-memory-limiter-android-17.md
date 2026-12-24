---
component: Android 17's Memory Limiter
status: reproduced
---

# Android 17 kills an app together with every program it started ("MemoryLimiter:AnonSwap")

Android 17 (API 37) · reproduced on an x86-64 emulator with a test limit, not on a real device

- **Symptom:** an app that runs large or many child processes, such as a browser, a build or a Linux desktop,
  disappears as a whole. There is no crash dump.
- **Cause:** Android 17 limits an app's memory, and the programs it started count towards the limit. On the emulator
  each of the app's Android processes had its own limit, and the kill came 30 seconds after it was passed. In the
  newer version that Google documents, all of the app's processes share one limit. Off the screen the limit is about
  half as large, even with a foreground service.
- **Fix:** in the app: run each heavy program tree from its own Android process, so that only that tree is killed.
  This works where each process has its own limit. It may not with the [newer version](#details).
  - **Workarounds for users:** lift the limit for one app with the adb command below. It is lost at a restart.

**How sure this is:** the rules come from Android's source and documentation. The kill was seen only on an emulator
whose limits were set low on purpose. Whether a phone or tablet you can buy enforces them wasn't checked.

## What to do

If you develop such an app:

- **Give each heavy tree its own process.** Declare services with their own `android:process`, bind them from your
  main process and start the program from there. On the emulator each had a limit of its own. The one that went over was
  killed with its child, and the others went on. With the newer version, where all processes share one limit, this may
  not help.
- **Expect a restart.** A service bound with `BIND_AUTO_CREATE` comes back at once. Don't start the same program again
  in a loop.
- **Tell the user why.** Read `ActivityManager.getHistoricalProcessExitReasons()`, as shown below.
- **Moving memory around doesn't help.** Anonymous memory, shared memory (memfd, tmpfs) and swap all count. Files
  mapped from storage don't.

If you use one, find the app's uid and exclude it:

```sh
adb shell cmd package list packages -U <package>
adb shell am memory-limiter ignore <uid>
```

`ignore none` turns the limit on again. The command remembers one uid.

## How to check

```sh
adb shell am memory-limiter status
adb shell dumpsys activity exit-info <package>
```

The first command prints the limits, or that the limiter is off. "Unknown command" means that this Android version
doesn't have it. In the second, look for `MemoryLimiter:AnonSwap` in the description. In an app, `getDescription()`
returns the same text. From Android 17 QPR2 on, `getReason()` returns `REASON_MEMORY_LIMITER`.

## Details

**Standard limits** in Google's documentation. "Visible" means that the app is on the screen, or that the app on the
screen uses the process.

| Device memory | Visible | Not visible | Swap, visible | Swap, not visible |
|---|---|---|---|---|
| 16 GB | 10 GiB | 5 GiB | 5 GiB | 5 GiB |
| 12 GB | 8 GiB | 4 GiB | 4 GiB | 4 GiB |
| 8 GB | 5 GiB | 3 GiB | 3 GiB | 3 GiB |
| 6 GB | 4 GiB | 2 GiB | 2 GiB | 2 GiB |

**Two versions are described.** They differ in what shares a limit:

| | Source of `android17-release`, and the emulator | Google's documentation in December 2026 |
|---|---|---|
| Shares one memory limit | one Android process and the programs it started | all processes of the app |
| Over the limit | Android kills that group after 30 seconds | the kernel ends the process that ran out |
| Settings file | `/vendor/etc/memory-limiter-config.xml`. Without it the limiter is off | `/system/etc/memory-limiter-config.xml` |

With the second version, separate processes may not help. `adb shell am memory-limiter status version` prints 2 where
that version is on.

**The 30 seconds are not a second chance.** In the source, the kill goes ahead even if the memory use falls again.

## Tested on

- An Android 17 emulator (API 37, x86-64, 4 GB) on 7 and 17 October 2026, with limits of 1024 MiB visible and 512 MiB
  not visible. The emulator image ships with the limiter off.
- An OPPO PKM110 and a tablet with Android 16, and an OPPO CPH2343 with Android 13, don't have the limiter.
- The `ignore` command comes from the documentation and wasn't tried.

## References

- [Memory Limiter](https://source.android.com/docs/core/perf/memory-limiter) in Android's documentation
- [App memory limits](https://developer.android.com/about/versions/17/behavior-changes-all) in Android 17's behaviour
  changes
- Android's source: [MemoryLimiter.java](https://android.googlesource.com/platform/frameworks/base/+/android17-release/services/core/java/com/android/server/am/MemoryLimiter.java)
- [Programs die with SIGKILL](processes-killed-sigkill-phantom-process-limit.md): the older limit on the number of
  child processes

**Also searched as:** OTHER KILLS BY SYSTEM
