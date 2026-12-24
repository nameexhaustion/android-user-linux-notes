---
devices: [TB522FU]
component: Android system bars, Theme.Translucent
status: observed
---

# The status bar turns black when a transparent activity opens over an app

▤ Lenovo TB522FU · Android 16 or 17 (ZUXOS), in split screen

- **Symptom:** an app opens a see-through activity, for example for a prompt. The status bar above the app turns black with
  white icons until the prompt closes.
- **Cause:** the see-through activity uses the old `Theme.Translucent`, whose window doesn't have the flag
  `FLAG_DRAWS_SYSTEM_BAR_BACKGROUNDS`. As the top window it decides how the status bar looks, and without the flag Android
  paints the bar black.
- **Fix:** in the app: give the activity a transparent theme based on Material, and copy the bar icons' colour from the
  window below. This was built but never run on a device.

![An app with a small prompt in front, twice. On the left the status bar above the app is black with white icons. On the right it has the same green as the app's top bar.](assets/status-bar-black-prompt.svg)

*Illustration with an invented app and prompt. The right side shows the intended look, not a tested result.*

## What to do

1. Base the theme on Material, which sets the flag, and make it see-through yourself:

   ```xml
   <style name="SeeThrough" parent="@android:style/Theme.Material.NoActionBar">
       <item name="android:windowIsTranslucent">true</item>
       <item name="android:windowBackground">@android:color/transparent</item>
       <item name="android:statusBarColor">@android:color/transparent</item>
       <item name="android:navigationBarColor">@android:color/transparent</item>
   </style>
   ```

2. Read `getSystemBarsAppearance()` from the `WindowInsetsController` of the window below, and pass the value in the intent.
   Set it in the new activity with `setSystemBarsAppearance`. Otherwise the icons can be white on a light bar.

## How to check

With the prompt open, run `adb shell dumpsys window windows` and find the prompt's window. With this fault
`DRAWS_SYSTEM_BAR_BACKGROUNDS` is missing from its flags. The app's own window below has it.

A status bar that is black without any activity on top has another cause, such as
[a native layer that was refused](../../devices/oppo/oppo-android-13-black-status-bar-native-layer.md).

## Tested on

- The fault: one prompt in xp on the TB522FU in split screen, on 28 November 2026. Full screen and other devices weren't
  checked.
- The fix: not tested. xp dropped the prompt a few days later.

**Also searched as:** Theme.Translucent.NoTitleBar · black status bar
