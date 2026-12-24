---
devices: [TB336FU]
component: Android's hiding of app overlays, Google Play Protect
status: workaround-tested
---

# An app's floating overlay disappears after adb install, while a Play Protect dialog is open

▤ Lenovo TB336FU · Android 15 (ZUI 17) · MediaTek MT6835 · Mali-G57

- **Symptom:** right after `adb install`, the overlay windows (`TYPE_APPLICATION_OVERLAY`) of all apps vanish. The app
  that owns them gets no error.
- **Cause:** Google Play Protect shows a dialog about the new app. While it is open, Android hides every app's overlay,
  so that none can cover the dialog.
- **Fix:** none needed in the app: the overlays come back when the dialog closes.
  - **Workarounds for users:** answer the dialog. On a test device, close it with the command below.

![A notes app with a floating row of keys along the bottom, twice. While a Play Protect dialog is open, the row is gone and a dashed outline marks its place. Once the dialog is closed, the row is there.](assets/overlay-hidden-by-play-protect.svg)

*Illustration. The app, the row of keys and the look of the dialog are invented. The dashed outline isn't on the
screen.*

## What to do

For test scripts that install an app and then look at its overlay:

```sh
adb shell am force-stop com.android.vending
```

This closes the Play Store and with it the dialog, without answering it.

Don't add code that shows the overlay again and again. Any window can ask Android for the same protection with
`Window.setHideOverlayWindows(true)`, so expect it in banking apps and permission dialogs too.

## How to check

```sh
adb shell dumpsys window windows | grep mForceHideNonSystemOverlayWindow
```

`true` at your overlay means that Android hides it.

## Tested on

- ▤ Lenovo TB336FU. The overlays went after each install and came back after the command. Other devices weren't recorded.

## References

- [`Window.setHideOverlayWindows`](https://developer.android.com/reference/android/view/Window#setHideOverlayWindows(boolean))

**Also searched as:** `SYSTEM_ALERT_WINDOW`
