---
devices: [YLE-W09]
component: Android's init and adbd
status: reproduced
---

# Programs started over adb die when Wireless debugging turns off, even with setsid or nohup

▤ Honor YLE-W09 · Android 16 (MagicOS 10) · Snapdragon 8 Gen 5 · Adreno 829

- **Symptom:** a helper that you started with `adb shell` disappears when Wireless debugging goes off, or
  when the device changes to another Wi-Fi network.
- **Cause:** turning off debugging stops adb's service on the device (`adbd`). Android's init then kills every
  process in that service's cgroup, and a program started over adb stays in it.
- **Fix:** none known that lets a program outlive `adbd`. In an app that depends on such a helper: notice when
  it goes away, and tell the user to start it again.
  - **Workarounds for users:** leave debugging on, and start the helper again after each reconnect.

## What to do

- **If your app depends on such a helper,** notice when it goes away and tell the user to start it again.
  [How a helper can notice a lost connection itself](../adb-and-build-tools/adb-helper-keeps-running-after-disconnect.md).
- **Losing the connection is harmless.** A detached program goes on when the cable or the network drops. Only
  the end of `adbd` kills it.
- **Stay on one Wi-Fi network** while the helper runs. Changing networks turned Wireless debugging off.
- **USB debugging as a second route** didn't work on this tablet. It went off when Wireless debugging was
  turned on, and didn't stay on without a cable.

`setsid`, `nohup` and ignoring SIGHUP don't help, because the kill goes by cgroup. The shell user can't move a
process out of it.

## How to check

```sh
adb shell cat /proc/<pid>/cgroup
```

A path that ends in `uid_0/pid_<number>`, with the number of the `adbd` process, will be killed with it.

## Tested on

- ▤ Honor YLE-W09, on 31 October 2026, with USB debugging off. A test program that had been detached with
  `setsid`, ignored SIGHUP and belonged to init still died when Wireless debugging was turned off.

## References

- AOSP: [service.cpp](https://android.googlesource.com/platform/system/core/+/refs/heads/main/init/service.cpp): when a service exits, `init` kills everything left in
  its process group.

**Also searched as:** shell helper
