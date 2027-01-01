---
devices: [YLE-W09]
component: MagicOS, SurfaceFlinger
status: workaround-tested
---

# Connecting a monitor over USB-C to HDMI restarts Android on the Honor MagicPad 4

▤ Honor YLE-W09 · Android 17 (MagicOS 11.0.0.118)

- **Symptom:** connecting an AOC 24G2W1G5 over USB-C to HDMI interrupted the whole Android session.
  Android appeared to restart repeatedly while connected. The tablet's
  refresh rate was already set to **High** before the crash. Whether High caused the crashes is unknown.
- **Cause:** Android's display service (SurfaceFlinger) crashes as it registers a display, because
  it can't find a refresh rate that fits its rules. Why no rate fits is unknown.
- **Fix:** none known.
  - **Workarounds for users:** **unplug the monitor if Android keeps restarting.** Save work
    before connecting again. Set the tablet's refresh rate to **Standard** (60 Hz) before
    plugging in the monitor. This worked once.

## What to do

With the monitor unplugged, open **Settings → Display & brightness → Refresh rate** on the tablet.
Choose **Standard**, then connect the monitor. The cost is that the tablet's own screen stays at 60 Hz.

## How to check

If the monitor only flashes black and Android keeps running, that is likely
[another fault](honor-magicos-switches-monitor-refresh-rate.md): check whether the monitor's refresh rate changed.
For this one, use adb after Android recovers to check the crash records and display settings.

```sh
adb shell dumpsys dropbox --print SYSTEM_TOMBSTONE
adb shell dumpsys dropbox SYSTEM_RESTART
adb shell settings get secure hw_screen_freq
adb shell dumpsys display
adb shell dumpsys SurfaceFlinger
```

Look for a SurfaceFlinger crash near the restart. On 28 December the call stack showed
`DisplayModeController::registerDisplay` calling into `RefreshRateSelector`. The abort began
`No matching frame rate modes for primary range even after ignoring the render range.`
The allowed range was 0–165 Hz for both the screen and the frames drawn for it.
The record didn't identify which display failed or its actual refresh rate.

Android logged `SYSTEM_RESTART` after the first two display registration crashes on 28 December.
On this tablet, restarting SurfaceFlinger also restarts Zygote, which starts Android apps
and system services.
Only one new registration crash record survived the apparent loop. The cause of a separate
full reboot is unknown.

## What adb showed

- **14 December:** the monitor worked at 60 Hz with 75 Hz already saved as its preferred rate.
- **25 December:** the earliest matching crash still on record followed the update to
  MagicOS 11.0.0.118 that day. Whether the update introduced the fault is unknown.
- **28 December, after recovery:** `hw_screen_freq` still read `1` (High) before the change to
  `0` (Standard).
- **Connected on Standard:** Android listed 50, 60 and 75 Hz at 1920 × 1080.
  The monitor ran at 60 Hz (`modeId 6`) while Android still preferred 75 Hz
  (`userPreferredModeId 7`). Match those IDs to `supportedModes` in `dumpsys display`.
  In `dumpsys SurfaceFlinger`, `activeDisplayMode` showed 60 Hz on both screens.
  The picture returned **before** the preferred mode was cleared.
- **Switched to Medium while connected:** the tablet ran at 90 Hz and the monitor at 60 Hz.
  Connecting on Medium wasn't tested.

## Tested on

- Honor MagicPad 4 (YLE-W09), MagicOS 11.0.0.118, with an AOC 24G2W1G5 on 28 December 2026.

**Also searched as:** boot loop · HDMI adapter
