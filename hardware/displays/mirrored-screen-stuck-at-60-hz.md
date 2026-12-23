---
devices: [TB336FU, TB710FU]
component: Android virtual displays that mirror a screen
status: workaround-tested
---

# A mirrored Android screen runs at 60 Hz on a 90, 120 or 144 Hz panel

▤ Lenovo TB336FU · Android 15 · MediaTek MT6835 · 90 Hz panel<br>
▤ Lenovo TB710FU · Android 16 · Snapdragon 8 Gen 3 · 144 Hz panel

- **Symptom:** a remote view of the screen updates at most 60 times a second, however fast the panel is.
- **Cause:** Android draws a virtual display at 60 Hz unless its creator asks for another rate.
- **Fix:** in the mirroring tool: on Android 14 or later, set the requested refresh rate to the panel's
  highest rate. Asking for less can leave the last change unseen.

## What to do

Build the display from a `VirtualDisplayConfig` with `setRequestedRefreshRate(rate)`. The older
`createVirtualDisplay` calls have no such setting. A tool that runs as the shell user and mirrors through
the hidden static `DisplayManager.createVirtualDisplay` has to build the config itself and pass it to the
display service.

**Ask for the panel's rate, not the stream's.** To send 60 fps from a 144 Hz panel, ask for 144 and let
the encoder drop frames with `max-fps-to-encoder`. That limit can drop the last frame of a change, so
also set `repeat-previous-frame-after` to two frame times (33 ms at 60 fps).

## How to check

Drag something quickly on the device and count the frames that arrive in the busiest second. Around 60
on a faster panel is this limit.

If a typed letter shows up only after the next key press, the display asks for less than the panel's rate.

## Details

- On the TB336FU, asking for the panel's rate gave 91 frames in the busiest second of a drag. A still
  screen sent almost nothing.
- On the TB710FU, a display that asked for 60 Hz on the 144 Hz panel could stay one key behind for
  seconds. Android draws such a display only on some of the panel's refreshes. A change that arrives on
  another one waits until something else changes. No stall was seen after asking for 144 Hz.

## Tested on

- xp's remote screen, which uses the same kind of display as scrcpy. scrcpy itself wasn't measured
  here.
- The value for `repeat-previous-frame-after` comes from reading the code and wasn't measured.

## References

- scrcpy: [pull request 7013](https://github.com/Genymobile/scrcpy/pull/7013), closed without merging, reports the same
  60 Hz limit on a 120 Hz Honor phone and the same fix.
- AOSP: [VirtualDisplayAdapter](https://android.googlesource.com/platform/frameworks/base/+/refs/heads/android16-release/services/core/java/com/android/server/display/VirtualDisplayAdapter.java) uses 60 Hz when no rate is requested.
