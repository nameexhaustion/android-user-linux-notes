---
devices: [YLE-W09]
component: Android cross-window blur (BlurController)
status: observed
---

# A window's blurred background turns opaque and back by itself

▤ Honor YLE-W09 · Android 16 (MagicOS 10)

- **Symptom:** a window with a blurred, see-through background suddenly becomes opaque, or shows a sharp picture
  behind its text. After a while the blur returns.
- **Cause:** Android turned blur off for all windows because the device was too hot. It does the same in battery saver
  and when blur is disabled in the settings.
- **Fix:** in the app: listen for the change and fall back to a stronger tint that is still see-through, so that the
  switch is hardly noticed. Not built or tested on a device.
  - **Workarounds for users:** let the device cool down. Choose an opaque theme if the changes disturb you.

![Three numbered frames of a terminal window. In frames 1 and 3 soft colours from behind it show through. In frame 2 it is a flat, solid grey.](assets/window-blur-turns-off.svg)

*Illustration. The terminal and the colours are invented. How long the blur stayed off was not recorded.*

## What to do

1. Register `WindowManager.addCrossWindowBlurEnabledListener` (Android 12 and later), and remove it when the window
   closes.
2. While blur is off, use a thicker tint: the picture behind is sharp and disturbs the text more. xp goes three fifths
   of the way to opaque, so a 75% tint becomes 90%.
3. Update windows that are already open. A window that reads the state only when it opens keeps its thin tint over a
   sharp picture.

Lenovo's TB710FU is a different case. There Android says that blur is on, but
[it isn't drawn](../../devices/lenovo/lenovo-zui-window-blur-not-drawn.md).

## How to check

```sh
adb shell dumpsys window | grep mBlurEnabled
adb shell dumpsys thermalservice | grep 'Thermal Status'
```

With thermal status 4 (critical), `mBlurEnabled` was `false`. At status 3 it was `true`.

## Tested on

- One tablet, on 21 October 2026, with its CPU cores at 85–92 °C. Battery saver was off, and so was the setting that
  disables blur.

**Also searched as:** isCrossWindowBlurEnabled · setBackgroundBlurRadius · `THERMAL_STATUS_CRITICAL` · glass
