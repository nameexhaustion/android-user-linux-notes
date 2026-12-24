---
devices: [PKM110]
component: ColorOS refresh rate control
status: observed
---

# An app drops to 60 Hz on a 120 Hz OPPO phone while it is animating

📱 OPPO PKM110 · Android 16 (ColorOS 16) · Dimensity 8350 · Mali-G615

- **Symptom:** an app that redraws all the time starts at 90 Hz and falls to 60 Hz after about three seconds. A
  tap brings back 90 Hz for some seconds.
- **Cause:** ColorOS's own refresh rate policy, by elimination. It ignored most of the ways in which an Android
  app can ask for a higher rate.
- **Fix:** none known. Asking for the 120 Hz display mode helped for less than three seconds. In the app, make
  the animation look right at 60 Hz.
  - **Workarounds for users:** try the refresh rate setting **High**. Its effect wasn't measured.

## What to do

**If you write the app,** make it look right at 60 Hz. Take the frame time from each vsync callback instead of
assuming 90 or 120 Hz. Android's refresh rate callback
[misses this change](oppo-coloros-refresh-rate-callback-misses-changes.md).

**If you use the phone,** try Settings > Display > Screen refresh rate > High. The phone was set to automatic
in these tests, so the effect of that setting wasn't measured.

## How to check

Run `adb shell dumpsys SurfaceFlinger` while the app is animating, and read the active mode. Check a few
seconds after the last touch, because a touch raises the rate.

An app can also cause this itself: a vote for 60 fps, for a video for example, gives 60 Hz too.

## Details

The panel has modes for 60, 90 and 120 Hz. The test app redrew its whole window without a pause:

| Request | What the panel did |
|---|---|
| None | 90 Hz, then 60 Hz after 2.7 s. A tap gave 90 Hz for about 7 s |
| 120 fps vote on the layer (`ASurfaceTransaction_setFrameRateWithChangeStrategy`) | No change |
| `REQUESTED_FRAME_RATE_CATEGORY_HIGH` on the view | No change |
| `preferredRefreshRate` on the window | No change. `dumpsys display` shows `mIgnorePreferredRefreshRate: true` |
| `preferredDisplayModeId` with the 120 Hz mode | 120 Hz for about 2.6 s of drawing, then 60 Hz |

Android's policy on the phone allowed apps 0–120 Hz, and SurfaceFlinger's content detection was off. The panel
does reach 120 Hz: the system's own animation for closing an app ran at that rate.

## Tested on

- PKM110 on 1 October 2026, with the refresh rate setting on automatic, in xp. Other apps weren't measured.
- One comparison phone, 📱 Honor LDY-AN00, held 120 Hz through 8 seconds of the same drawing.

**Also searched as:** setFrameRate · `oplus_customize_screen_refresh_rate` · Reno13 · stutter
