---
devices: [YLE-W09, LDY-AN00, CPH2343]
component: MagicOS power management
status: workaround-tested
---

# An app freezes on MagicOS, or an install stalls, although Android says the app is running

▤ Honor YLE-W09 · Android 16 (MagicOS 10) · Snapdragon 8 Gen 5<br>
📱 Honor LDY-AN00 · Android 17 (MagicOS 11) · MediaTek MT6993<br>
📱 OPPO CPH2343 · Android 13 (ColorOS 13) · Snapdragon 695

- **Symptom:** the app stops responding until your next tap, for example right after you open a menu. Or
  a file transfer or installation in the background stops, although the phone is awake.
- **Cause:** the system froze all of the app's threads. On the YLE-W09, Honor's power service did it. How
  the system chooses the app is unknown.
- **Fix:** none known.
  - **Workarounds for users:** allow the app unrestricted battery use, which stopped the menu freezes on the tablet.
    If a transfer has stalled, open the app and leave it visible.

## What to do

- **The app hangs while you use it:** in the battery settings, set the app to **Manage manually** and
  exempt it from battery optimization.
- **If you develop an app,** you can offer a button that opens Honor's app launch page. Its action is
  `hihonor.intent.action.HSM_STARTUPAPP_MANAGER`, or `huawei.intent.action.HSM_STARTUPAPP_MANAGER` on older
  systems. List both under `<queries>` in the manifest. We haven't tried the button on a device.
- **An installation or transfer has stalled:** open the app that receives it and keep it in front. The
  transfer went on by itself on both phones, with no retry. Waking the screen isn't enough: it changed
  nothing on the CPH2343, and the LDY-AN00 was awake already.

## How to check

Read the kernel's state during the stall, because Android's own can be wrong. If `adb shell` isn't
allowed to read these files, `run-as <package>` works for a debuggable app.

1. Find the process with `adb shell ps -A | grep <package>`.
2. Read `/proc/<pid>/cgroup`.
   - On newer devices (LDY-AN00), take the path after `0::`, and read `cgroup.events` in that folder under
     `/sys/fs/cgroup`. `frozen 1` means frozen.
   - On older ones (CPH2343), a line that ends in `freezer:/frozen` means frozen. It changes to
     `freezer:/thaw` when the app resumes.
3. Compare this with `isFrozen` in `adb shell dumpsys activity processes <package>`.

The [Linux control group documentation](https://docs.kernel.org/admin-guide/cgroup-v2.html) describes the
kernel's flag. An app that hangs by its own fault isn't frozen.

## Details

**YLE-W09.** In a
[Perfetto scheduling trace](https://perfetto.dev/docs/data-sources/cpu-scheduling), all threads of the app
blocked together for 3.06 seconds, right after the menu took focus, and resumed at the next click. A second
copy of the app froze for about 20 ms once a second. The wakeup came from
Honor's power management program, `hwpged`. The app was in front the whole time. Changing the theme, which
removed the blur, didn't help. Neither copy was exempt from battery optimization then.

**LDY-AN00.** During an installation, Android's Activity Manager reported `isFrozen=false` for the
installer's process, and its control group reported `frozen 1`. The phone was awake and showed the home
screen. Opening the app changed the group to `frozen 0`, and the transfer finished.

**CPH2343.** ColorOS had put the installer in the kernel's older freezer group. After the screen was woken,
the group and the amount of data read stayed the same. Opening the app thawed it.

## Tested on

- ▤ Honor YLE-W09 on 21 October 2026. That unrestricted battery use stopped the freezes was reported the
  same day, not measured.
- 📱 Honor LDY-AN00 on 13 December 2026 and 📱 OPPO CPH2343 on 19 December 2026, one stalled installation
  each. The battery setting wasn't tested on the phones, and the program that froze them wasn't identified.
- The disagreement between Android and the kernel was seen on the LDY-AN00 only. On the CPH2343, Android's
  own report wasn't recorded.

**Also searched as:** iAware · installer stuck · stalled install · app not responding · Magic8 Pro Air · MagicPad 4
