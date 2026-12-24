---
devices: [TB336FU]
component: Android 15's PhoneWindow (android-15.0.0_r1)
status: workaround-tested
---

# After recreate(), an edge-to-edge app is padded by the system bars again (first Android 15 release)

▤ Lenovo TB336FU · Android 15 (ZUI 17)

- **Symptom:** an app draws behind the system bars. After `recreate()`, for a new theme or density, its content sits between
  the bars instead. Calling `setDecorFitsSystemWindows(false)` again changes nothing.
- **Cause:** `recreate()` keeps the window of an activity that is on the screen. In Android's first Android 15 release, the kept
  window gets the framework's own padding for the bars back, and then ignores the call that would remove it.
- **Fix:** in the app: make the view around `android.R.id.content` pass the insets on without using them. Android's source has
  the repair from `android-15.0.0_r2` on.

## What to do

Run this after `setContentView`, each time the activity is created:

```java
window.setDecorFitsSystemWindows(false);        // still needed before Android 15
View content = window.getDecorView().findViewById(android.R.id.content);
if (content != null && content.getParent() instanceof View root && root.getFitsSystemWindows()) {
    root.setOnApplyWindowInsetsListener((v, insets) -> insets);
}
```

Your own views then get the insets and have to keep clear of the bars themselves, as in any edge-to-edge app.

The version number doesn't tell you whether a device has the repair, since both releases are Android 15. The listener does
no more than the repaired Android does, so xp sets it everywhere.

## How to check

Log the position of `android.R.id.content` on the screen before and after `recreate()`. On the TB336FU the content ran from
78 to 1570 pixels after it, instead of over the whole height. An activity that is closed and opened again is right.

## Details

This is in Android's source, for an app that Android 15 forces to draw edge to edge (target SDK 35):

1. For a kept window, the constructor of `PhoneWindow` starts with `mDecorFitsSystemWindows = true` and applies it to the
   window at once. From then on, the root view is padded by the bars.
2. `generateLayout` later finds that edge to edge is enforced and sets the field to `false`, but doesn't apply it.
3. `setDecorFitsSystemWindows` returns at once while edge to edge is enforced.

[`android-15.0.0_r2`](https://android.googlesource.com/platform/frameworks/base/+/refs/tags/android-15.0.0_r2/core/java/com/android/internal/policy/PhoneWindow.java)
differs from
[`android-15.0.0_r1`](https://android.googlesource.com/platform/frameworks/base/+/refs/tags/android-15.0.0_r1/core/java/com/android/internal/policy/PhoneWindow.java)
in this file by one line, which copies the value from the kept window. The line is also in `android-15.0.0_r36` and
`android-16.0.0_r1`. Checked on 24 December 2026.

## Tested on

- ▤ TB336FU, 3 November 2026: xp's terminal, which recreates itself when its see-through look is turned on or off. With the
  listener, the text ended in the right place each time.
- The repaired Android releases were read, not run. No other device was tested, and neither was an app that uses AppCompat,
  which arranges these views differently.

**Also searched as:** WindowInsets · fitsSystemWindows · status bar · navigation bar · theme change · targetSdk 35
