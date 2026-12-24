---
devices: [TB710FU]
component: MediaProjection in an app that shares more than once
status: observed
---

# A screen share goes blank when the same app starts a second one, and Android doesn't say so

▤ Lenovo TB710FU · Android 16

- **Symptom:** a share stops sending pictures when the user picks another source. `MediaProjection.Callback.onStop`
  isn't called, and the first share doesn't resume when the second one ends.
- **Cause:** an app has one active projection. Android pauses the recording of the earlier virtual display and leaves
  it without content.
- **Fix:** in the app: end the first share yourself before you start another, and tell whoever is receiving it.
  - **Workarounds for users:** stop sharing, then share again.

## What to do

1. Keep track of the share that is running.
2. When the user agrees to a new one, stop the old `MediaProjection` and release its virtual display. Close the stream
   to its receiver, so that it doesn't wait for more frames.
3. Then create the new display.

To show two sources at once, use one projection and combine the pictures yourself.

## How to check

`adb shell dumpsys SurfaceFlinger` shows no layers for the first share's virtual display. `adb logcat` has a line from
the window manager about pausing the recording session.

A share that stops without a second one has another cause: [the image reader ran
full](../video/screen-share-freezes-imagereader-limit.md).

## Tested on

- Chrome for Linux with Discord in xp, 12 October 2026, when Chrome changed the shared source.
- The fix is in xp, but a test of just this case isn't recorded.

**Also searched as:** VirtualDisplay · onStop not called
