---
devices: [YLE-W09]
component: MagicOS scaling of floating windows
status: observed
---

# A dialog or app window has tiny contents on an external monitor on Honor's MagicOS

▤ Honor YLE-W09 · Android 16 (MagicOS 10), with a 1920 × 1080 monitor

- **Symptom:** on the monitor's desktop, a window's text and buttons are less than half their normal size. The
  windows around it look right.
- **Cause:** MagicOS lays out every floating window for the tablet's 400 dpi and shrinks the finished picture. An
  app that adapts to the monitor's 213 dpi as well is made smaller twice.
- **Fix:** in the app: size from `densityDpi` in the window's configuration, not from the monitor. xp's change
  to do so wasn't checked on a device.
  - **Workarounds for users:** open the window on the tablet and move it to the monitor.

![A monitor with a file dialog over a normal window. On the left the dialog's list and button are less than half the size they should be and fill only a corner of it. On the right they match the window behind.](assets/tiny-dialog-on-monitor.svg)

*Drawn from measured values: the contents are 2.4 times too small. The windows are invented.*

## What to do

**In an app:**

- Read `getResources().getConfiguration().densityDpi` from the window's own activity. It stays at 400 on both
  screens. Don't use the monitor's density, or display metrics that may come from it.
- Don't treat the window's bounds as pixels of the monitor. They can be larger than the whole monitor.
- Don't wait for a configuration change when the window moves to the other screen. Only the scale of its
  picture changes, so the app isn't restarted or told.

**On the tablet:** an app's window that was opened on the tablet and then moved to the monitor had the right
size. Closing the dialog and opening it again may also help: one of several openings was right.

## How to check

Open the window on the monitor and run `adb shell dumpsys activity activities`. With this scaling, the window's
configuration says `400dpi` and its bounds can go past the monitor's edge. `adb shell dumpsys SurfaceFlinger`
shows the scale of the layer.

## Details

| | On the tablet | On the monitor |
|---|---:|---:|
| Density of the screen | 400 dpi | 213 dpi |
| Density the app is told | 400 dpi | 400 dpi |
| Scale of the finished picture | 0.79 | 0.420675 |
| Looks as if drawn for | about 316 dpi | about 168 dpi |

The monitor's scale is the tablet's 0.79 × 213 / 400. To turn a length in the window's bounds into pixels on the
screen, multiply it by the scale.

One window measured 3424 pixels wide in its bounds, on a monitor of 1920. The app drew all of them, and the GPU
shrank the picture 2.4 times.

**The tiny dialog.** A GTK file dialog from a Linux app was laid out at scale 1 instead of 3. Its window was at
400 dpi the whole time. The likely reason is that Android's display metrics still held the monitor's 213 dpi,
which couldn't be seen directly. One such dialog corrected itself after about 30 seconds.

The same scaling can also put
[clicks in X11 apps in the wrong place](../../linux/x11-and-wayland/xwayland-clicks-land-off-target.md).

## Tested on

- ▤ YLE-W09 on 19 and 23 October 2026, with one monitor. The scales come from Android's window and layer
  dumps.
- The change that takes the density from the configuration was built into xp. No later check on the monitor is
  recorded.
- Newer MagicOS versions weren't measured.

**Also searched as:** tiny window · small text · file picker · `GDK_SCALE` · DisplayMetrics · freeform · mFreeformScale · bounds larger than screen · PC mode · MagicPad 4
