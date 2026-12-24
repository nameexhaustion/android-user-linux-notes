---
devices: [YLE-W09]
component: Android's Display class, asked through an application or service context
status: observed
---

# Camera preview is a quarter turn out, or an app gets the wrong screen size, while a monitor has focus

▤ Honor YLE-W09 · Android 16 (MagicOS 10), with an external monitor

- **Symptom:** while you use a window on the monitor, a camera preview comes out on its side. Or an app lays
  something out on the tablet with the monitor's size.
- **Cause:** the app asks Android for the tablet's screen, but through a context that isn't tied to a screen.
  Android then answers with the process's own configuration, which followed the monitor here.
- **Fix:** in the app: ask through a window context for the screen you mean. xp's camera fix does this and
  hasn't been confirmed on a device.
  - **Workarounds for users:** click a window on the tablet, so that the monitor loses focus. This wasn't tried.

![Two video call windows with a self-view. On the left the person lies on their side, a quarter turn out. On the right the person is upright.](assets/camera-preview-quarter-turn.svg)

*Illustration. The scene and the direction of the turn are invented.*

## What to do

These calls are affected when the `Display` comes from the application's or a service's context, even if you
asked `DisplayManager` for a certain screen: `Display.getRotation`, `getRealSize` and other values that depend on
the rotation.

Create a window context for the screen instead:

```java
Display screen = context.getSystemService(DisplayManager.class).getDisplay(Display.DEFAULT_DISPLAY);
Context onScreen = context.createWindowContext(screen, WindowManager.LayoutParams.TYPE_APPLICATION_OVERLAY, null);
int rotation = onScreen.getDisplay().getRotation();
Rect size = onScreen.getSystemService(WindowManager.class).getMaximumWindowMetrics().getBounds();
```

- **Use the built-in screen for the built-in cameras,** wherever your window is. The cameras turn with the
  device.
- **Don't trust a window context that you have kept for long.** On this tablet, one kept answering with the
  landscape size after the monitor was unplugged and the tablet turned to portrait, and it never recovered.
  Compare it with a new one after a screen is removed or turned.
- xp has the permission to show windows over other apps, which belongs to the window type above. Without that
  permission it wasn't tried.

## How to check

With the monitor focused and the tablet in landscape, log `getRotation()` for the default display from both
contexts. Compare them with the rotation of display 0 in `adb shell dumpsys display`. With this fault, the
application context gives the monitor's 0° while the tablet is at 90°.

## Details

**In Android's source.** `Display.getRotation` returns the rotation from the configuration of the resources that the
`Display` belongs to, and the screen's own rotation only if that is undefined. `getRealSize` uses the largest bounds in
the same configuration. Both are in
[`Display.java`](https://android.googlesource.com/platform/frameworks/base/+/refs/heads/android16-release/core/java/android/view/Display.java)
of Android 16, checked on 22 December 2026. The tablet's own copy does the same for the rotation. So this isn't
special to Honor, but other makers' devices weren't tested.

Android's documentation warns that
[application and service contexts](https://developer.android.com/reference/android/content/Context#createWindowContext(int,%20android.os.Bundle))
may not follow the configuration that is seen on the screen.

**The camera case.** The front camera's sensor is mounted at 270°. With the tablet at 90°, its pictures need no
turn. The app read the monitor's 0° and turned them by 270°, and the self-view in a Google Meet call was a quarter
turn out.

**The size case.** An app that measured the tablet got the monitor's width of 1920 pixels.

## Tested on

- ▤ YLE-W09: the size on 21 October, the camera on 6 November and the outdated window context on 19 November 2026.
- The camera fix passed unit tests and a review of the code. No later look at the preview with a focused monitor is
  recorded.
- Why the kept window context stopped following the tablet is unknown.

**Also searched as:** sideways camera · rotated preview · WindowMetrics · `ROTATION_90`
