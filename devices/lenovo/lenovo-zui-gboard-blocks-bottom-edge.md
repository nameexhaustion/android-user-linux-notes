---
devices: [TB336FU]
component: Android's keyboard navigation bar on ZUI before Android 16
status: workaround-tested
---

# Floating Gboard blocks taps along the bottom edge of the screen on Lenovo's ZUI

▤ Lenovo TB336FU · Android 15 (ZUI 17)

- **Symptom:** while Gboard floats above an app, buttons at the bottom of the screen are visible but don't
  react.
- **Cause:** the keyboard also takes touches in a strip along the whole bottom edge, where it draws its own
  navigation bar. Android tells the app nothing about the strip.
- **Fix:** in the app: keep controls above the strip, 48 dp (96 pixels here), while a keyboard is shown
  without a bottom inset.
  - **Workarounds for users:** close Gboard.

## What to do

In the app, raise the bottom controls when all of these are true:

- the system is ZUI on Android 15 or older;
- the keyboard is visible, but its bottom inset is empty;
- the framework resource `config_imeDrawsImeNavBar` is true;
- the screen's navigation bar is thinner than the resource `navigation_bar_frame_height`.

A docked keyboard needs no extra space, because its inset already includes the strip. After raising the
controls, check that they react while Gboard floats.

## How to check

Leave the keyboard floating and run these on a test device. Keep the output private.

- `adb shell dumpsys input`: the InputMethod window's `touchableRegion` has a full-width strip at the
  bottom.
- `adb shell dumpsys input_method`: `mImeDrawsImeNavBar=true`, and a `NavigationBarFrame`.

## Details

| What the app saw | What Android's input system saw |
|---|---|
| No keyboard inset, and a navigation inset of 30 px | The keyboard owned the bottom 96 px |
| Its row of keys in the bottom 87 px | Every key inside that strip |

A keyboard can take touches outside its visible keys
([`InputMethodService.Insets`](https://developer.android.com/reference/android/inputmethodservice/InputMethodService.Insets)).
When it draws the navigation bar,
[Android 15's navigation controller](https://github.com/aosp-mirror/platform_frameworks_base/blob/android-15.0.0_r1/core/java/android/inputmethodservice/NavigationBarController.java#L283-L328)
adds that bar to the touch area, even for a floating keyboard.

An app can't detect this, because `config_imeDrawsImeNavBar` was true on every device below that used
gesture navigation:

| Device, with gesture navigation | Screen's bar | Strip |
|---|---:|---|
| ▤ TB336FU, ZUI, Android 15 | 30 px | 96 px, blocks taps |
| ▤ TB710FU, ZUI, Android 16 | 38 px | None |
| ▤ TB522FU, ZUI, Android 17, taskbar shown | 150 px | None; the taskbar draws the buttons |
| ▤ Honor YLE-W09, MagicOS, Android 17 | 56 px | 55 px, inside the screen's bar |
| 📱 Samsung SM-S731B, One UI, Android 17 | 45 px | None (Samsung Keyboard) |
| 📱 OPPO CPH2343, ColorOS 13 | 48 px | 48 px, the same as the screen's bar |

## Tested on

- TB336FU, in landscape with gesture navigation. Raising the controls restored taps, and so did closing
  Gboard.
- Why ZUI on Android 16 behaves differently is unknown. The other rows were only read, not tapped.

**Also searched as:** IME · WindowInsets
