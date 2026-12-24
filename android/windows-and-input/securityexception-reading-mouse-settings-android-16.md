---
component: Android 16's hidden mouse settings
status: observed
---

# App crashes with SecurityException when it reads mouse_reverse_vertical_scrolling on Android 16

Android 16 · device model not recorded

- **Symptom:** an app that reads the system's mouse settings crashes. If it reads them on a touch or a
  mouse event, every touch crashes it.
- **Cause:** Android 16 added the settings as hidden ones that apps may not read. On older versions the
  names are unknown and the call returns your default, so the same code works there.
- **Fix:** in the app: catch `SecurityException` around each read and use the default. This wasn't confirmed on
  the device that crashed.

## What to do

```java
static int mouseSetting(ContentResolver resolver, String name, int fallback) {
    try {
        return Settings.System.getInt(resolver, name, fallback);
    } catch (SecurityException e) {
        return fallback;
    }
}
```

An ordinary app then can't follow the user's choice for reversed scrolling or swapped buttons.

| Setting | Can an app read it? |
|---|---|
| `mouse_reverse_vertical_scrolling` | no, throws on Android 16 |
| `mouse_swap_primary_button` | no, throws on Android 16 |
| `pointer_speed` | yes |

The same applies to any hidden setting that Android doesn't mark as readable. The message contains
"is not readable".

## Tested on

- xp's on-screen trackpad, which crashed on every touch. No log could be collected. The cause comes from
  the app's code and Android's `Settings.java`, and the fix wasn't confirmed on the device that crashed.

## References

- AOSP: [Settings.java](https://android.googlesource.com/platform/frameworks/base/+/refs/heads/android16-release/core/java/android/provider/Settings.java) throws for a setting that isn't
  marked readable.

**Also searched as:** `@Readable`
