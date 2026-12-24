---
devices: [SM-S731B]
component: One UI 9 window manager
status: workaround-tested
---

# Taps pass through a floating window to the app behind it on Samsung's One UI 9

📱 Samsung SM-S731B · Android 17 (One UI 9)

- **Symptom:** a floating window is visible, but taps on it reach the app underneath.
- **Cause:** the window's own surface had no picture, because the app draws only in child layers. One UI 9
  then gives the window an empty touch area.
- **Fix:** in the app: put a transparent buffer the size of the window on its own surface.

![A finger taps a button in a floating window. On the left, a list row of the app behind is selected instead. On the right, the button reacts.](assets/samsung-tap-pass-through.svg)

*Illustration. Left: One UI 9. Right: the same with the fix below, or on One UI 8.5. The apps are invented.*

## What to do

Only apps that take over the window's surface and draw in child layers are affected.

1. On One UI, post one fully transparent buffer the size of the window to the parent surface.
2. Post it again whenever the size changes.

It costs the memory of one buffer for each floating window. xp does this on every
One UI version (`ro.build.version.oneui` is set).

## How to check

In `adb shell dumpsys input`, compare the window's `frame=` with where it is on screen. In the affected case
the frame was empty, `[97,2178][97,2178]`, for a window at `[97,155][993,2178]`. SurfaceFlinger also listed
the window's layer as `nothing to draw`.

## Tested on

- SM-S731B: with the buffer, taps arrived before and after resizing. Samsung's window manager code was not
  read, so the cause is inferred from the dumps.
- ▤ SM-X610 with Android 16 (One UI 8.5) was not affected. It is a different device, so this doesn't show that
  the One UI version decides.
- DeX and split screen were not tried.

**Also searched as:** freeform · takeSurface · ASurfaceControl · touchableRegion · tap passes through · Galaxy S25 FE
