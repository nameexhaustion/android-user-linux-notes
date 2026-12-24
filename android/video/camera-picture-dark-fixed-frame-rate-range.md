---
component: Camera2 apps that ask for a fixed frame rate
status: observed
---

# The camera picture is much darker in your app than in the camera app

Any device · Android Camera2

- **Symptom:** in a dim room, a video call or camera preview is dark, while the phone's own camera app shows a bright
  picture.
- **Cause:** the app asks for a fixed frame rate, such as `[30, 30]`. No picture can then be exposed for longer than
  33 ms.
- **Fix:** in the app: ask for a range such as `[15, 30]`. The camera then takes fewer pictures in the dark instead of
  darker ones.
  - **Workarounds for users:** turn on more light, or choose a lower frame rate if the app offers one.

![A person in a room, twice. On the left, at a fixed 30 frames a second, the picture is dark. On the right, at 15 to 30 frames a second, it is much brighter.](assets/camera-dark-fixed-rate.svg)

*Illustration with an invented room. The left side has half the light, the most that 1/30 s can lose against 1/15 s.
The difference was seen, not measured.*

## What to do

1. Read `CONTROL_AE_AVAILABLE_TARGET_FPS_RANGES` from the camera's characteristics.
2. Among the ranges whose upper end is the rate you want, choose the one whose lower end is nearest 15. Use a fixed
   range only if there is no other.
3. Set it as `CONTROL_AE_TARGET_FPS_RANGE`.
4. Don't assume a steady 30 frames per second afterwards. Use the pictures' timestamps.

In the NDK the key is `ACAMERA_CONTROL_AE_TARGET_FPS_RANGE`.

## How to check

Read `SENSOR_EXPOSURE_TIME` from the capture results in a dim room. If it stops at about 33 ms while
`SENSOR_SENSITIVITY` is high, the frame rate is the limit.

## Tested on

- Chrome for Linux with a phone's or tablet's camera in xp, compared by eye with Android's camera app in October 2026.
  The model wasn't recorded.
- A comparison after the change isn't recorded either.
- If the dark parts are cut off to pure black, look at [Chrome's reading of a webcam's brightness
  range](../../linux/apps/chrome-webcam-dark-areas-black-full-range.md).

**Also searched as:** dark preview · exposure
