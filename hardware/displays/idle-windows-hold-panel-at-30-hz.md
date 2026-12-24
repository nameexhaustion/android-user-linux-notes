---
devices: [TB522FU]
component: Android refresh rate voting (SurfaceFlinger)
status: observed
---

# Panel stays at 30 Hz while typing because an app's idle windows outvote the active one

▤ Lenovo TB522FU · Android 17 (ZUXOS 2.5) · Snapdragon 8 Elite · Adreno 830

- **Symptom:** a desktop with several windows of one app stays at 30 Hz while the focused window draws.
  Pressing keys doesn't raise the rate.
- **Cause:** three idle windows asked for exactly 30 Hz and outweighed two drawing windows that asked
  for 120 Hz. A touch raises the panel's rate, but a key press doesn't.
- **Fix:** in the app: let a window ask for the lowest rate only while it has focus, and clear the
  request when it loses focus. This change wasn't measured on the tablet.

## What to do

Set `preferredDisplayModeId` to 0 in every window that isn't focused. Then only the window in use can
hold the panel at a low rate. The panel may use more power, because unfocused windows no longer ask it
to slow down.

## How to check

`adb shell dumpsys SurfaceFlinger` lists each layer's vote and the active mode. This fault shows several
`30 Hz Exact` votes from idle windows, next to votes for 120 Hz, with the panel at 30 Hz.

## Tested on

- ▤ Lenovo TB522FU in Desk mode, 25 November 2026.
- The Lenovo TB710FU seemed to follow the highest request instead, so the result depends on the device.

**Also searched as:** slow typing · keyboard scrolling · refresh rate vote
