---
devices: [TB522FU]
component: Gboard floating toolbar and Android refresh rate voting
status: observed
---

# Gboard's floating toolbar becomes jerky while you drag it over another app

▤ Lenovo TB522FU · Android 16 or 17 (ZUXOS) · Snapdragon 8 Elite · Adreno 830

- **Symptom:** dragging Gboard's floating toolbar is smooth for about three seconds, then falls to 30
  fps.
- **Cause:** the app underneath asks for 60 Hz or less, and the panel slows down. Touches on the
  toolbar go to Gboard, so the app doesn't learn that it should ask for more.
- **Fix:** partial. In the app: drop low refresh rate requests while the keyboard is visible. Whether
  this covers the floating toolbar wasn't checked.

## What to do

While Android reports the keyboard as visible
([`WindowInsets.Type.ime()`](https://developer.android.com/reference/android/view/WindowInsets.Type#ime())),
withdraw the requests your windows make for idle content or video, and keep requests for high rates.
Check first whether the toolbar alone counts as a visible keyboard on your device. xp works this way, but
the resulting drag speed wasn't measured.

## How to check

Drag the toolbar over the app, then over a text field in Chrome. Over Chrome it stayed smooth. A
Perfetto trace shows the panel's rate falling during the drag.

## Details

Gboard drew 95–120 frames per second for about three seconds, then a steady 30. In the trace it waited
25–31 ms for each free buffer, and the panel went from 120 to 60 Hz about six seconds in. The app's
request came from steady 60 fps content that xp had classed as video. An idle window asks for 30 Hz.

## Tested on

- ▤ Lenovo TB522FU, 11 December 2026, one drag of about 45 seconds over an xp window. The report names
  Android 16, but other tests of this tablet that month ran on Android 17.

**Also searched as:** floating keyboard · jerky drag
