---
devices: [TB710FU]
component: Android refresh rate selection, mouse pointer
status: timing-tested
---

# The mouse pointer moves at 30 Hz while the app under it doesn't draw

▤ Lenovo TB710FU · Android 16 (ZUXOS 1.5) · Snapdragon 8 Gen 3 · Adreno 750

- **Symptom:** the panel stays at 30 Hz while you move a mouse over a page or window that doesn't change, so the
  pointer can take only 30 steps a second.
- **Cause:** Android draws the pointer at the panel's current rate. The app had asked for the slowest rate while idle, and
  moving the mouse didn't raise it.
- **Fix:** in the app: ask for a fast rate while the mouse moves, until one second after it stops.

## What to do

1. On each hover or drag event from a mouse, set the window's `preferredDisplayModeId` to the fast mode.
2. One second after the last event, go back to what you asked for before.
3. **Choose the fastest mode that isn't above the user's limit.** The setting `peak_refresh_rate` holds it, 120 on this
   tablet. Asking for 144 Hz gave 120 Hz while the app drew, but only 60 Hz while it stood still.

If the app has several windows, [their idle requests can outvote this one](idle-windows-hold-panel-at-30-hz.md).

## How to check

Move the mouse over a still window and watch the active mode in `adb shell dumpsys SurfaceFlinger`.

## Tested on

- ▤ Lenovo TB710FU, 3 October 2026, with a simulated mouse over a still Chrome page: 30 Hz before the change. With it,
  120 Hz, and 30 Hz again one second after the last movement. The rate was read from Android; how the pointer looked wasn't
  noted.
