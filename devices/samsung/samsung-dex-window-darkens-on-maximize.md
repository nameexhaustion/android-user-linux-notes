---
devices: [SM-S731B]
component: Samsung DeX's window opening animation
status: workaround-tested
---

# A window goes dark for a moment when it is maximized or restored in Samsung DeX

📱 Samsung SM-S731B · Android 17 (One UI 9), DeX on a monitor

- **Symptom:** the window turns dark grey when you maximize it, or nearly black when you restore it, and then
  its content comes back. In some versions of the app the old, small picture showed through the new window.
- **Cause:** the app opens a new window for the new size. DeX fades that window in before the app has drawn
  anything in it.
- **Fix:** partial, in the app: when restoring, show a picture of the old window from the start.
  **Maximizing is still open.** The best attempt leaves about 150 ms of darkness.

![Twelve numbered frames. While maximizing, frame 2 is dark grey and in frame 3 the page fades in. While restoring without the fix, frame 7 is nearly black. With the fix, the page shows in frames 10 to 12.](assets/dex-maximize-darkens.svg)

*Illustration. The window sizes are measured. The page, the shades and the number of frames are invented.*

## What to do

This applies if your app replaces its activity with a new one when the window is maximized or restored.

**Restoring,** when the new window is smaller than the old one:

1. Capture the old window's picture before you start the new activity.
2. Show it in the new activity from `onCreate`.
3. Remove it when content of the right size has been drawn, or after a time limit. The app that was tested
   allowed 300 ms from the moment its content was attached, and 1 s in all.

**Maximizing:** don't show the picture from `onCreate`. DeX then cross-fades the old small picture with the
stretched one. It looked better to add the picture only when the new content was being attached, but
the dark phase before that remains.

An animation of your own doesn't help. DeX ignored `ActivityOptions.makeCustomAnimation(0, 0)` and played its
own.

## How to check

Record the monitor and step through the frames. `adb logcat` names `DesktopTasksTransitionHandler` when DeX
runs the opening animation itself.

## Details

| Change | What the recording showed |
|---|---|
| Maximize, picture added when content is attached | About 150 ms dark, then 2–3 frames of cross-fade to the content |
| Maximize, picture from `onCreate` | About 5 frames of cross-fade between the old picture and the stretched one, then a fade from grey of about 130 ms |
| Restore, picture added when content is attached | DeX's own picture of the page fades to nearly black over about 5 frames. The window stays empty for 100–190 ms |
| Restore, picture from `onCreate` | Not measured; no flash was seen |

The dark phase while maximizing is grey, not black: in four maximize and four restore cycles, no
frame was more than 2% nearly black. The old window's blur, fading in underneath, adds to the grey.

Android also puts a light splash screen in the new window, removed about 210 ms after the start. Whether it
adds to the flash was not tested.

## Tested on

- SM-S731B with a 1920 × 1080 monitor, in xp. The restore fix was
  judged by eye.
- That other apps which replace their window meet the same animation is inferred. Apps that keep their
  activity through the resize were not checked.
- DeX on a device's own screen was not checked.

**Also searched as:** flicker · black flash · overrideActivityTransition · unmaximize · Galaxy S25 FE
