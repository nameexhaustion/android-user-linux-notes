---
devices: [YLE-W09]
component: MagicOS split-screen handle (HnMultiWindowBar)
status: workaround-tested
---

# In split screen, Honor's handle covers the top of the app

▤ Honor YLE-W09 · Android 16 (MagicOS 10)

- **Symptom:** in split screen, a small pill lies over the top middle of each app and covers a tab, title or button
  there.
- **Cause:** MagicOS draws the handle over the app and hides the status bar. The app's insets are 0 there, so nothing
  tells it about the handle.
- **Fix:** in the app: in split screen on MagicOS, leave the usual height of the status bar free at the top.

![The top of an app in split screen, twice. On the left a dark pill lies over the name of the middle tab. On the right the app starts lower and the pill lies above the tabs.](assets/split-handle-covers-tab.svg)

*Drawn from measured values: the pill is 150×80 pixels, at the top middle of a half that is 1500 pixels wide. The app
and the look of the pill are invented.*

## What to do

1. Check for split screen: `isInMultiWindowMode()` is true, and the window isn't floating.
2. If the status bar's inset is 0, use `WindowInsets.getInsetsIgnoringVisibility(WindowInsets.Type.statusBars())` for
   the space at the top. That call wasn't tried here; the tested app used the status bar's known height, 80 pixels.
3. Fill the space with the colour of your title bar. Leave it out for content that is meant to be full screen, such as
   a video.

## How to check

`adb shell dumpsys window windows` lists `HnMultiWindowBar` while two apps share the screen. It was 150 × 80 pixels,
centred at the top of each half.

## Tested on

- xp on the YLE-W09, 21 October 2026, with the tablet in landscape. Portrait wasn't tried.
