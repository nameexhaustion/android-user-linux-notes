---
devices: [TB522FU]
component: ZUI launcher (Quickstep), focused screen
status: observed
---

# The Recents key opens Recents on the monitor instead of the tablet on Lenovo's ZUI

▤ Lenovo TB522FU · Android 17 (ZUXOS 2.5.10.107), gesture navigation, with a monitor

- **Symptom:** you use the tablet's own screen, but the Recents key shows the recent apps on the monitor. Home and
  Back work on the right screen.
- **Cause:** Android sends the key to the tablet, but ZUI's launcher still believes that the monitor has the focus.
- **Fix:** none known.
  - **Workarounds for users:** swipe up from the bottom edge of the tablet and hold. To repair the key, switch the focus to a
    window on the monitor and then back to one on the tablet.

## What to do

**If you write a remote-control app:** sending the key to a certain screen isn't enough here. Check afterwards which
screen opened Recents.

**Workarounds for users:** the repair was done with adb. A click into a window on each screen should do the same, but wasn't tried.

1. Find the task ids: `adb shell dumpsys activity activities` lists the top resumed task of each screen.
2. Give the focus to the monitor's task: `adb shell am task focus <monitor task>`.
3. Give it back to the tablet's: `adb shell am task focus <tablet task>`.

Step 3 alone doesn't help. Android already has the focus on the tablet, so nothing changes and the launcher learns
nothing.

Be careful with the cards in Recents: swiping one away
[ends the whole app](lenovo-zui-recents-swipe-ends-whole-app.md).

## How to check

Compare the two answers while the fault is present:

| Command | What to read | With the fault |
|---|---|---|
| `adb shell dumpsys window` | `mTopFocusedDisplayId` | 0, the tablet |
| `adb shell dumpsys activity service com.zui.launcher/com.android.quickstep.TouchInteractionService` | `focusedDisplayId` | The monitor's id |

## Details

In the log, Android completed the key press on display 0. Nine milliseconds later the launcher toggled Recents on
the monitor. The same happened with `adb shell input -d 0 keyevent 187`.

After the repair, the same command opened Recents on the tablet. How the launcher's record became outdated is
unknown.

## Tested on

- One tablet in one session, on 20 December 2026. The key came from a remote keyboard and from adb. A physical
  keyboard was not tried.
- The swipe was made once with adb, on the tablet's home screen.

**Also searched as:** `KEYCODE_APP_SWITCH` · `KEYCODE_RECENT_APPS` · overview
