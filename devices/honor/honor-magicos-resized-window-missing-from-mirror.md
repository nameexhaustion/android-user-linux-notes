---
devices: [YLE-W09]
component: MagicOS window resizing
status: observed
---

# A window disappears from scrcpy and other screen mirrors while you resize it on MagicOS

▤ Honor YLE-W09 · Android 17 (MagicOS 11) · Snapdragon 8 Gen 5 · Adreno 829

- **Symptom:** while you drag the corner of a floating window, the tablet shows a plain panel with the
  app's icon. A mirrored screen shows neither the window nor the panel, only what is behind them.
- **Cause:** MagicOS hides the window during the drag and puts the panel outside the part of the screen
  that mirroring tools copy.
- **Fix:** none known for a live mirror.
  - **Workarounds for users:** release the window, and it comes back. To record a resize, use Android's own recorder.

![The same moment twice. The mirror shows only the browser behind; the tablet also shows a plain panel with the app's icon where the window is.](assets/resize.svg)

*Illustration of the layers recorded during a resize. The dashed line marks where the panel is missing; the apps are invented.*

## What to do

**If you need the resize in a recording,** use Android's own recorder, which did capture the panel.

## How to check

Record with `adb shell screenrecord /sdcard/resize.mp4` while you watch the mirror, and resize a window.
With this fault, the recording shows the panel and the mirror doesn't. A recording that looks right
therefore says nothing about what the remote viewer saw.

## Details

**Where the panel is.** In a layer dump, the panel is a sibling of the main display's layer tree, not part
of it. [scrcpy](https://github.com/Genymobile/scrcpy) 3.3.4 and xp both mirror only that tree.
[Android's screen recorder](https://android.googlesource.com/platform/frameworks/av/+/refs/heads/main/cmds/screenrecord/screenrecord.cpp)
copies the whole display, so it gets both.

## Tested on

- ▤ Honor YLE-W09, MagicOS 11.0.0.108, on 19 December 2026. The symptom was seen with xp and with scrcpy.
  The layers were recorded during a resize with xp connected.

**Also searched as:** resize veil · remote screen
