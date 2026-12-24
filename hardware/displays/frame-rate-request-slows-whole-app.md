---
devices: [TB710FU]
component: Android frame rate requests (Surface.setFrameRate)
status: workaround-tested
---

# One window's 60 Hz request drops the whole app to 48 fps on a 144 Hz panel

▤ Lenovo TB710FU · Android 16 (ZUXOS 1.5) · Snapdragon 8 Gen 3 · Adreno 750

- **Symptom:** the panel stays at 144 Hz, but every window of the app receives only 48 frame callbacks
  per second.
- **Cause:** one layer asked for 60 Hz with `setFrameRate`. Android limits the callbacks of the app's
  whole user id to an even fraction of the panel's rate, here 144 / 3 = 48.
- **Fix:** in the app: remove the frame rate request. If a window needs a lower rate, ask for a display
  mode with `preferredDisplayModeId` instead.

## What to do

- Look for frame rate requests on every layer of the app, not only in the slow window. A video player's
  request can slow a text editor in the same app.
- Clear the request when the video stops. Full-rate callbacks returned as soon as it was withdrawn.
- Use
  [`preferredDisplayModeId`](https://developer.android.com/reference/android/view/WindowManager.LayoutParams#preferredDisplayModeId)
  where the panel itself may change its rate. It changes the panel's mode and doesn't limit the app's
  callbacks.

Android describes requests in its
[frame rate guide](https://developer.android.com/media/optimize/performance/frame-rate).

## How to check

`adb shell dumpsys SurfaceFlinger` lists the panel's active mode and the frame rate overrides per user
id. With this fault the mode stays at 144 Hz and your app's user id has an override of 48 Hz.

## Details

Both ways an app can follow the display saw the limit: the refresh callbacks and the frame timelines,
which gave a rate of 47.98 Hz. In another setup on the tablet, a request for 30 Hz was also applied as a
limit, with the panel at 60 Hz.

**A still screen can stay at 144 Hz.** With xp in front, the panel kept 144 Hz for 9 seconds without a new
frame, although Android's idle timer is 2 seconds. What held it there is unknown. Clearing the frame rate request
didn't lower it. Asking for the slowest mode with `preferredDisplayModeId` did, about 1.3 seconds after the last
frame. In a later series, with ZUI's refresh rate on
[Intelligent](../../devices/lenovo/lenovo-zui-refresh-rate-setting-changes-by-itself.md), the panel went only to 60 Hz.

## Tested on

- ▤ Lenovo Xiaoxin Pad Pro GT (TB710FU), ZUXOS 1.5 on Android 16, October 2026.

## References

- AOSP: [RefreshRateSelector.cpp](https://android.googlesource.com/platform/frameworks/native/+/refs/heads/android16-release/services/surfaceflinger/Scheduler/RefreshRateSelector.cpp) (`getFrameRateOverrides`) picks one
  rate for each user id.

**Also searched as:** Choreographer · frame pacing
