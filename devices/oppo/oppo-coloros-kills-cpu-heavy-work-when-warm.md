---
devices: [PKM110]
component: ColorOS background and heat management (Athena)
status: observed
---

# A long CPU-heavy program ends with only "Killed" on an OPPO phone

📱 OPPO PKM110 · Android 16 (ColorOS 16) · Dimensity 8350

- **Symptom:** a program that keeps all cores busy inside an Android app stops partway. The shell prints
  `Killed`, and there is no crash report.
- **Cause:** ColorOS ended it for its high CPU load while the phone was warm. Android's limit on the number of
  child processes looks the same from the shell but is a different rule.
- **Fix:** none known.
  - **Workarounds for users:** let the phone cool down, use fewer threads, or split the job. None of this was tested.

## What to do

These steps follow from the cause. They weren't tested:

- Let the phone cool down, and use fewer threads.
- Split a long job, and save its progress, so that you can go on after a kill.

First check which rule ended your program, because the
[limit of 32 child processes](../../android/app-sandbox/processes-killed-sigkill-phantom-process-limit.md) does
have a fix.

## How to check

Read the system log soon after the kill:

```sh
adb logcat -d | grep -iE "cpuhighload|continuous high load|KillPidStrategy"
adb logcat -d -b events | grep am_kill
```

| What you find | Who ended it |
|---|---|
| `android.cpulimit.cpuhighload`, "continuous high load", or Athena's `KillPidStrategy` with your program's process number | ColorOS, for the CPU load |
| `Trimming phantom processes` in the events log | Android, for too many child processes |

`adb shell dumpsys thermalservice` shows how warm the phone is. The status was 2, "moderate", at these kills.

## Details

The program was the benchmark of 7-Zip with 8 threads. ColorOS ended it twice in one evening.

An earlier test run stressed the GPU for a long time instead. There OPPO's `o-kill` ended the whole app. The
same kind of run was then started from a shell outside the app (`adb shell run-as <package>`). That way out
wasn't tried for 7-Zip.

## Tested on

- PKM110, in xp. The GPU run was on 24 October 2026, the 7-Zip runs on
  5 November.
- The load and temperature at which ColorOS steps in weren't measured.

**Also searched as:** signal 9 · phantom process · Reno13
