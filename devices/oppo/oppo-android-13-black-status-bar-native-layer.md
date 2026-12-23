---
devices: [CPH2343]
component: ASurfaceControl_createFromWindow on an activity's window
status: workaround-tested
---

# Black status bar with unreadable dark icons because ASurfaceControl_createFromWindow returns null

📱 OPPO CPH2343 · Android 13 (ColorOS 13) · Adreno 619

- **Symptom:** the strip behind the status bar is black, and the clock and icons on it are dark, so they
  can't be read. The app had asked for a light strip.
- **Cause:** the app draws the strip as a native layer below its window. On this phone Android refuses to
  create that layer, and the window's own black shows instead.
- **Fix:** in the app: check for null, and create the layer with Java's `SurfaceControl` instead.

![The top of a phone screen twice. With the native layer missing, the status bar is black and its dark icons can't be seen. With a Java layer, the bar is light grey and the icons are readable.](assets/status-strip-black.svg)

*Illustration. The light grey is the recorded colour, #E1DEDB. The app and the icons are invented.*

## What to do

This concerns apps that call `ASurfaceControl_createFromWindow` on the surface they got from
`Window.takeSurface`.

1. Treat a null result as normal, and fall back.
2. In the fallback, build a `SurfaceControl` in Java and attach it with
   `getRootSurfaceControl().buildReparentTransaction(…)`. The tested version drew a 1 × 1 buffer in the
   colour and scaled it to the strip.
3. Ask for dark icons only once the light strip exists.

## How to check

Look in `adb logcat` for this line when the window opens:

```text
SurfaceComposerClient::createWithSurfaceParent error Invalid argument
```

Then look for your layer's name in `adb shell dumpsys SurfaceFlinger`. With this fault it isn't there.

An opaque status-bar colour in the app's theme can hide the strip as well. Here the theme had one too, but
making it transparent changed nothing on the screen until the layer existed.

## Details

The same call works on tablets with Android 16 and 17. Why this phone refuses it wasn't traced, so the cause
may be Android 13 or ColorOS. The tested code allows the fallback from Android 12L (API 32).

## Tested on

- CPH2343 in portrait, with Chrome for Linux in xp, on 14 December 2026.
- No other Android 12L or 13 device was tried. Rotation and split screen weren't checked with the fallback,
  nor light icons over a dark strip.
