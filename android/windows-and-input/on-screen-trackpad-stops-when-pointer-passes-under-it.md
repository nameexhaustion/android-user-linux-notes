---
component: Overlay windows that drive a virtual mouse
status: workaround-tested
---

# An on-screen trackpad stops following the finger when the pointer moves under it

Any device · Android

- **Symptom:** you move the mouse pointer with an on-screen trackpad. When the pointer comes to where the trackpad
  itself is, it jumps and then stops, although your finger is still moving.
- **Cause:** the virtual mouse's events now go to the trackpad's own window. Android cancels the finger's gesture
  there, because a second device has started to use the same window.
- **Fix:** in the app: while a finger is on the trackpad, let other input pass through its window.
  - **Workarounds for users:** drag the trackpad to another corner.

## What to do

1. On the finger's `ACTION_DOWN`, set `FLAG_NOT_TOUCHABLE` on the overlay window. The gesture under way continues.
2. On `ACTION_UP` and `ACTION_CANCEL`, remove the flag.
3. Remove it as well when you hide or rebuild the window, or it stays dead to touch.

**The window fades while it has the flag.** Android limits an overlay that lets touches through to an opacity of 0.8.
Give the window that opacity all the time, from `InputManager.getMaximumObscuringOpacityForTouch()`, and nothing
changes when a finger lands.

**An alternative on Android 14 and later** is an empty region with `AttachedSurfaceControl.setTouchableRegion()`. It
keeps the window opaque. But mouse events over the trackpad then have to be dropped, because the app below doesn't
trust touches through an opaque overlay. This variant was built, not tried.

## How to check

Log `ACTION_CANCEL` in the trackpad's view, and move the pointer under the trackpad with your finger. With this fault
the cancel comes when the pointer enters the window.

## Tested on

- xp's on-screen trackpad with Android's own virtual mouse (uinput), October 2026. The flag was tried on a device; the
  model wasn't recorded.
- The constant opacity was built, not tried.
