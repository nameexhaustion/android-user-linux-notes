---
devices: [TB522FU]
component: Electron on X11, minimum window size in WM_NORMAL_HINTS
status: observed
---

# An X11 Electron window stays shrunk after it moves to a monitor with a lower scale

▤ Lenovo TB522FU · Android version not recorded · with a 1920 × 1080 HDMI monitor

- **Symptom:** you move an app such as ChatGPT from a high-density screen to a normal monitor and make its
  window narrower. Everything in it is then drawn too small, here at 56% of normal size.
- **Cause:** the app still asks for the minimum window size it had on the first screen, in pixels: 1440 × 1800
  instead of 480 × 600. The window manager shrinks the picture to fit that much into the window.
- **Fix:** in the window manager: rescale the app's size limits when the X scale changes. This passed a unit
  test and wasn't tried with the app.
  - **Workarounds for users:** make the window wider; a wide one looked right.

![The same chat window twice at the same size. On the left everything in it is drawn at 56 percent, so its text is tiny. On the right it has its normal size.](assets/electron-x11-shrunk-window.svg)

*Illustration. The ratio is the measured one; the app and the window's size are invented.*

## What to do

- **Window managers and compositors:**
  1. Keep each window's minimum and maximum size as the app set them, together with the X scale at that moment.
  2. Use them multiplied by the current scale and divided by the stored one. Round the minimum up and the
     maximum down.
  3. When the app sends the same values again, keep the stored scale. Only a changed value is the app's answer
     to the new scale.
  4. When the scale changes, work out the size of every X11 window again.
- **Workarounds for users:** widen the window past the old minimum, 1440 pixels here. Starting the app again on the monitor
  should also help, since it then begins at the lower scale, but this was not tried.

With the change to the window manager, a program that means its limits as fixed pixels gets them scaled as
well. That matters only if they are large.

## How to check

1. Run `xprop WM_NORMAL_HINTS` and click the window. Note the minimum size.
2. Run `xrdb -query | grep Xft.dpi`. A value of 96 means scale 1.

If the minimum is still the one from the denser screen, this is the fault. A window manager that doesn't
shrink windows will probably refuse to make the window smaller instead.

## Details

The tablet ran X at scale 3. On the monitor X was at scale 1 (`Xft.dpi` 96), and ChatGPT drew at that scale. Its
minimum stayed at 1440 × 1800, three times 480 × 600, even after several resizes.

If the app is too *large* on the monitor instead, see [X11 apps are oversized](../x11-and-wayland/x11-apps-oversized.md).

## Tested on

- The ChatGPT desktop app under Xwayland in xp, which has its own window manager. That window manager shrinks a
  window's picture when the window is below the app's minimum.
- The rescaling passed a unit test on a computer. It was not tried on the tablet or with the app.
- Other Electron versions and current Chromium were not checked.

**Also searched as:** size hints · tiny text · PMinSize
