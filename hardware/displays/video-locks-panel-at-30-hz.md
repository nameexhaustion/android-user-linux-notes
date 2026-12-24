---
devices: [TB710FU]
component: Refresh-rate control that follows the measured video rate
status: workaround-tested
---

# A 60 fps video gets stuck at 30 fps when the app lowers the panel to the rate it measures

▤ Lenovo TB710FU · Android 16 · 144 Hz panel

- **Symptom:** a 60 fps video sometimes plays at 30 fps from its first second and never recovers.
- **Cause:** the app matched the panel to the frames it counted. Chrome sent 30 frames a second for a
  moment while the video started, so the panel went to 30 Hz. At 30 Hz no more than 30 frames can be
  counted, so the app never saw that it was wrong.
- **Fix:** in the app: take the video's rate from the decoder, not from what reaches the screen. Never
  go below 60 Hz on a count of screen frames alone.

## What to do

This applies to a compositor, player or browser that sets `preferredDisplayModeId` from content.

- **Count decoded frames.** A decoder processes nearly every frame, whether it is shown or not. Chrome
  decodes in bursts (at 24 fps, 8 frames every 320 ms), so fit a line over about four seconds.
- **Raise the rate only for a burst,** such as four frames within 160 ms. With three frames in 120 ms, a
  blinking caret plus text that updated ten times a second held the panel at 144 Hz.
- **Keep a decision for a few seconds.** Without that, a YouTube video switched the panel between 60 and
  144 Hz every second or two, and each switch turned the picture grey during HDR.
- **Raise the rate when the user scrolls.** A browser draws video and page into one window, and at 60 Hz
  the page can't show that it wants more.
- **Count keys and captured mouse movement as input too.** On the TB710FU a game next to a 30 fps Discord stream ran at
  30 Hz until they did, because only the ordinary pointer had counted.

## How to check

While the video plays, run `adb shell dumpsys SurfaceFlinger --scheduler` and read the active mode. A
30 Hz mode with a 60 fps video is this fault. Start the video several times, since it doesn't happen on
every start.

## Details

The test was a 60 fps YouTube video at 720p in Chrome for Linux. It locked at 30 Hz in 3 of 13 starts.
With the rate taken from the decoder it locked in 0 of 13, and the window drew 61 to 63 fps. A real
30 fps stream still got 30 Hz.

At 144 Hz, 60 fps content is shown for two and three refreshes in turn, which is visible as judder. That
is the reason to match the panel at all.

## Tested on

- xp, which chose the panel's mode itself. This is not a fault in Android's own refresh-rate control.

**Also searched as:** adaptive refresh rate · game next to a video
