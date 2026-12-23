---
devices: [CPH2343]
component: Android's cpusets for app processes
status: observed
---

# Programs started by an Android app keep the CPU cores the app had when it started them

📱 OPPO CPH2343 · Android 13 (ColorOS 13), kernel 5.4 · Snapdragon 695 · Adreno 619

- **Symptom:** a build or other long job that an app runs as a child process is much slower on some days. How fast it
  is depends on whether the app was on the screen when the job started.
- **Cause:** Android moves the app between groups of cores (cpusets) as it comes and goes. It moves only the app's own
  process. Child processes stay in the group they were started in.
- **Fix:** in the app: start long jobs while the app is on the screen (the slow case wasn't tested).
  - **Workarounds for users:** open the app before you start a long job, not from a notification.

## What to do

- A job started in front keeps all cores, also after you leave the app.
- A job started in the background, for example from a notification action, should keep only the small cores until it
  ends, even if you open the app later. This follows from the rule and wasn't tried.

## How to check

```sh
adb shell 'ps -A -o PID,PCY,NAME | grep <name>'
adb shell cat /proc/<pid>/cpuset
adb shell grep Cpus_allowed_list /proc/<pid>/status
```

Compare the app with its child. On the CPH2343:

| | App | Child process |
|---|---|---|
| App on the screen | `/top-app`, CPUs 0–7 | `/top-app`, CPUs 0–7 |
| 8 seconds after pressing Home | `/background`, CPUs 0–3 | `/top-app`, CPUs 0–7 |
| App opened again | `/top-app`, CPUs 0–7 | `/top-app`, CPUs 0–7 |

## Tested on

- 📱 OPPO CPH2343, 29 September 2026, with one `sleep` started while the app was in front, and no foreground service.
- **Newer Android may differ.** Android's source has a change, `phantom_processes_fix`, that is meant to move child
  processes along with the app. It sits behind a flag, and no device with it was tested.

## References

- [Cgroup abstraction layer](https://source.android.com/docs/core/perf/cgroups) in Android's documentation
- Android's source: `setProcessGroupForPhantomProcessOfApp` in
  [PhantomProcessList.java](https://android.googlesource.com/platform/frameworks/base/+/refs/heads/main/services/core/java/com/android/server/am/PhantomProcessList.java)
