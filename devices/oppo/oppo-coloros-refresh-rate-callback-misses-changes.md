---
devices: [PKM110]
component: AChoreographer_registerRefreshRateCallback
status: workaround-tested
---

# Android's refresh rate callback reports 90 Hz while the panel runs at 60 Hz

📱 OPPO PKM110 · Android 16 (ColorOS 16) · Dimensity 8350 · Mali-G615

- **Symptom:** an app that times its frames by the refresh rate callback runs at the wrong pace after
  the panel changes its rate.
- **Cause:** `AChoreographer_registerRefreshRateCallback` didn't report the change. Why ColorOS leaves
  it out is unknown.
- **Fix:** in the app: take the refresh period from the frame timelines of `AChoreographer_postVsyncCallback`
  (Android 13 and later).

## What to do

In each vsync callback, subtract the expected presentation time of the first frame timeline from that of
the second. The difference is the current refresh period, and it was right within one frame of a change.
Android documents both in its
[Choreographer reference](https://developer.android.com/ndk/reference/group/choreographer).

## How to check

Log the callback's rate while you watch the active mode in `adb shell dumpsys SurfaceFlinger`. With this
fault the mode changes and the callback stays silent.

## Details

The panel went from 90 to 60 Hz 2.7 seconds into an animation. The callback reported 90 Hz when it was
registered and 120 Hz when the app closed, and nothing between. In that run it missed three of four
changes.

## Tested on

- 📱 OPPO Reno13 (PKM110), ColorOS 16, October 2026. The frame timelines were also right on 📱 Honor LDY-AN00 and
  ▤ Lenovo TB710FU.
