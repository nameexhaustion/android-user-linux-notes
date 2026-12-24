---
devices: [YLE-W09]
component: MagicOS display policy
status: observed
---

# USB-C monitor flashes black when the tablet's refresh rate changes or the camera opens on MagicOS

▤ Honor YLE-W09 · Android 16 (MagicOS 10) · Snapdragon 8 Gen 5 · Adreno 829

- **Symptom:** a monitor on USB-C goes black for a moment and changes its refresh rate, although you
  set a fixed rate for it. It happens when an app on the tablet starts or stops drawing, and when
  the camera opens or closes.
- **Cause:** the monitor's rate follows the tablet's own screen, and MagicOS also lowers it while
  the camera is open. The rule MagicOS applies is unknown.
- **Fix:** partial, in the app: stop asking for a refresh rate on the tablet's screen while a monitor is
  connected. Nothing tested prevents the switches from MagicOS itself or from the camera.
  - **Workarounds for users:** keep the camera closed while the flash would disturb you.

![Four numbered frames of a monitor behind a tablet. The monitor goes black when the camera opens on the tablet, comes back at 60 hertz, and goes black again when the camera closes.](assets/monitor-black-camera.svg)

*Illustration with invented screens. The refresh rates are the recorded ones for a 120 Hz monitor. How long it stayed
black is not shown.*

## What to do

**If you develop an app:** while a monitor is connected, set
`WindowManager.LayoutParams.preferredDisplayModeId` to 0 on your windows on the tablet's screen, and
restore it when the monitor is disconnected. Your app then gives up smoother scrolling and a rate
matched to video for that time. Don't request a mode for windows on the monitor either.

**If you own the tablet:** keep the camera closed while the flash would disturb you. Setting the
monitor to 60 Hz doesn't hold it there: it still goes to 120 Hz whenever the tablet's screen goes up. Whether it avoids the flash from
the camera hasn't been tested. In xp, leave **Settings → Display → Pause refresh-rate votes when a
monitor is connected** on. It is on by default on MagicOS and off elsewhere.

## How to check

Poll `adb shell dumpsys SurfaceFlinger --displays` and compare the active mode of both screens at the
moment of the flash. With this fault, the monitor's mode changes together with the tablet's, or when
the camera opens. Three other faults look similar:

| What you see | Likely fault |
|---|---|
| The monitor stays black, and `dumpsys display` shows `mIsEnabled=false` for it | [Heat turned the monitor off](../../hardware/displays/monitor-stays-off-after-heat.md) |
| Repeated disconnects, each with a new display ID, while thermal status is 0 | The USB-C link: cable, dock or port |
| The rate changes, and the monitor returns within seconds | This page |

## Details

**The monitor follows the tablet's screen.** Android's display manager held the user's fixed 60 Hz
for the monitor, but SurfaceFlinger's policy for it allowed any rate. During 90 seconds of polling,
the monitor went to 60 Hz when the tablet's screen did, and to 120 Hz when the tablet's screen went
to 90 Hz. One of these rises came about 50 ms after xp asked for 120 Hz on the tablet. Two others
had no request from xp before them, which is why pausing an app's requests can only remove some of
the switches. Both drops came 6–7 s after xp asked for 60 Hz.

**The camera is a separate trigger.** With the monitor set to 120 Hz, opening the camera dropped it
to 60 Hz, closing it restored 120 Hz, and opening it again dropped it again. Each change blanks the
monitor for a moment; how long wasn't measured. Honor's own camera app did the same. Android's display
manager still asked for 120 Hz throughout, so the decision is made below it.

**Sometimes the monitor disconnects as well.** In a later run under heavy load, three rate changes
removed the monitor from Android's display list for between 65 ms and 9 s. It came back at 60 Hz
before returning to 120 Hz.

The rate of the tablet's own screen also depends on the app in front, in a way that isn't explained:
see [the YLE-W09's page](honor-yle-w09.md#seen-not-explained).

## Tested on

- ▤ Honor MagicPad 4 (YLE-W09), MagicOS on Android 16, with a 120 Hz AOC monitor on USB-C in Extend
  mode, in November 2026. Mirror mode, other monitors and other Honor devices weren't tested.
- How often the monitor still switches with an app's requests paused hasn't been measured.

**Also searched as:** Dynamic · Medium · DisplayManager · monitor black flash · 165 Hz
