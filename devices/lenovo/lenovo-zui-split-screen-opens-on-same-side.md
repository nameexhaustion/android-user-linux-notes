---
devices: [TB522FU]
component: ZUI window manager, FLAG_ACTIVITY_LAUNCH_ADJACENT
status: workaround-tested
---

# Lenovo's ZUI opens a split-screen app on top of the other one while a monitor shows a window

▤ Lenovo TB522FU · Android 17 (ZUXOS 2.5.10.107)

- **Symptom:** you pick an app for the right half of a split, and it opens on the left, over the app that was
  there.
- **Cause:** while any app window is visible on the extended monitor, ZUI turns off the tablet's "open in the
  other half" target.
- **Fix:** none known. No change to the launch helps.
  - **Workarounds for users:** minimize every window on the monitor, then open the app. The monitor can stay connected.

![A split screen after the map was picked for the right half, twice. On the left the map covers the left half, where mail was, and the right half still shows the list of apps. On the right mail and the map are side by side.](assets/split-opens-on-same-side.svg)

*Illustration. The sides are the recorded ones. The apps are invented.*

## What to do

**In an app,** no change to the launch helps. `FLAG_ACTIVITY_LAUNCH_ADJACENT` was set in the launches that
failed and in the ones that worked.

## How to check

Run `adb logcat -b system` and minimize and restore a window on the monitor:

- `ShellTaskOrganizer` prints `set launch adjacent flag root enabled=false` when a window appears there, and
  `enabled=true` when the last one is minimized.
- `WindowManager` prints `Using specified launch-adjacent task` for a launch that goes to the other half.

## Details

**A launch from `adb shell` can't test this.** `am start` with `FLAG_ACTIVITY_LAUNCH_ADJACENT` (`0x1000`) opened a
full-screen window over the split in all 4 launches on a TB336FU, 3 of them with the flag. Android 15
[clears the flag when there is no source activity](https://android.googlesource.com/platform/frameworks/base/+/android-15.0.0_r1/services/core/java/com/android/server/wm/ActivityStarter.java#2723),
and the shell has none. The result says nothing about whether an app's own launch works.

## Tested on

- One session with several windows. Restoring Chrome alone was enough to bring the fault back.
- With Android 16 (ZUXOS 2.0.15) on the same model, both apps opened on one side for about 20 minutes and then
  stopped doing so by themselves. The trigger is unknown. Other launch flags, a delay and a launch through a
  `PendingIntent` didn't help.
- The shell launches: TB336FU, ZUI 17.0.10.260 (Android 15), 29 December 2026.

**Also searched as:** launchAdjacent · extended desktop
