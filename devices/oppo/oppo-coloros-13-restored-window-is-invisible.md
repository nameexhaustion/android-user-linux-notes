---
devices: [CPH2343]
component: ColorOS 13 freeform windows
status: workaround-tested
---

# An app's window disappears when it is restored to a floating window on ColorOS 13

📱 OPPO CPH2343 · Android 13 (ColorOS 13)

- **Symptom:** an app leaves full screen for a floating window, and only the launcher is visible. Choosing the
  app in Recents shows nothing.
- **Cause:** the phone accepts a launch in Android's freeform mode but never draws such a window. Android still
  reports it as visible.
- **Fix:** in the app: request freeform only if the device declares
  `android.software.freeform_window_management`; otherwise stay full screen.

![Three numbered frames of a phone. In frame 1 an app fills the screen. After it is told to become a floating window, and again after it is picked in Recents, only the home screen shows.](assets/restored-window-gone.svg)

*Illustration with an invented app and home screen.*

## What to do

Check with `PackageManager.hasSystemFeature(PackageManager.FEATURE_FREEFORM_WINDOW_MANAGEMENT)`. Don't rely on the
setting `enable_freeform_support`: it is 1 on this phone. Honor's MagicOS is the opposite, and shows freeform
windows without declaring the feature.

## How to check

`adb shell dumpsys activity activities` lists the task as `freeform` and `visible=true` while the screen shows the
launcher. Recents logs `would transfer to compact`.

## Details

ColorOS 16 has its own floating windows, and they confuse the same checks. On an OPPO PKM110, a floating Chrome was
a full-screen task drawn at 0.808 of its size, with `isInMultiWindowMode()` returning true. An app can't enter or
leave that state: the call needs a permission that only system apps get. The menu on the window's handle works.

## Tested on

- CPH2343 with Chrome for Linux in xp. With the check, the window stays full screen and usable.
- 📱 PKM110 with Android 16 (ColorOS 16) for the comparison.

**Also searched as:** FlexibleTaskController
