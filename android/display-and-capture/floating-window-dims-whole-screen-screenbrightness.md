---
component: Android window brightness (WindowManager.LayoutParams.screenBrightness)
status: observed
---

# A small floating window dims the whole screen as soon as it opens

Lenovo tablet with ZUI, Desk mode · model not recorded

- **Symptom:** an app opens in a floating window, and the whole display goes dark, with everything else on it.
- **Cause:** the window asks for minimum brightness with `screenBrightness`. That sets the brightness of the display, not
  of the window.
- **Fix:** in the app: ask for it only while the window fills the screen (not tested on a device).
  - **Workarounds for users:** close the window.

![A tablet's desktop with a mail window and a small black window, twice. On the left everything on the screen is very dark. On the right the screen has its normal brightness.](assets/floating-window-dims-screen.svg)

*Illustration with invented windows. How dark the screen became was not measured.*

## What to do

1. Leave `screenBrightness` at `BRIGHTNESS_OVERRIDE_NONE` when the window opens.
2. Set a low value once the window covers the whole display, and the status bar and the taskbar are hidden.
3. Clear it as soon as a bar shows, the window shrinks, or it moves to another display.
4. To make only your window darker, draw a dark layer over its content.

This matters for screen savers, "black screen" apps, video players and readers with a brightness control of their own.

## How to check

Open the app in a floating window beside another one. With this fault, the other window gets darker too.

## Tested on

- A user saw it on a Lenovo tablet on 11 December 2026. The change was built and tested only without a device.

## References

- [`screenBrightness`](https://developer.android.com/reference/android/view/WindowManager.LayoutParams#screenBrightness)
- [Turn a tablet's screen off while it keeps running](turn-tablet-screen-off-while-it-keeps-running.md)
