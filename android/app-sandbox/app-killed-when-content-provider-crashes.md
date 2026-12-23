---
devices: [YLE-W09]
component: Android's ContentResolver and ActivityManager
status: observed
---

# An Android app is killed with "DEPENDENCY DIED" when another app's ContentProvider crashes

▤ Honor YLE-W09 · Android 16 (MagicOS 10) · Snapdragon 8 Gen 5 · Adreno 829

- **Symptom:** your app ends without a crash of its own. Android's exit record says `DEPENDENCY DIED`, and at
  the same time another app has crashed.
- **Cause:** `ContentResolver.call` holds a stable reference to the other app's provider while it runs.
  Android kills every app that holds one when the provider's process dies.
- **Fix:** in the app: call the provider through an unstable client. This change wasn't tested on a device.

## What to do

```kotlin
val client = resolver.acquireUnstableContentProviderClient(authority)
val result = try {
    client?.call(method, arg, extras)
} catch (e: DeadObjectException) {
    null
} finally {
    client?.close()
}
```

`acquireUnstableContentProviderClient` returns null when there is no such provider. If the other app dies
during the call, you get a `DeadObjectException` instead of being killed.

The time in which Android starts the other app counts too. A provider that crashes at startup takes its
caller with it.

## How to check

```sh
adb shell dumpsys activity exit-info <package>
```

Look for `reason=12 (DEPENDENCY DIED)`.

## Tested on

- ▤ Honor YLE-W09, on 18 November 2026: seen with one app that called a provider in another.

## References

- [ContentResolver](https://developer.android.com/reference/android/content/ContentResolver) in Android's
  reference.
- AOSP: [ContentProviderHelper.java](https://android.googlesource.com/platform/frameworks/base/+/refs/heads/main/services/core/java/com/android/server/am/ContentProviderHelper.java)
  ends the dependent app with `REASON_DEPENDENCY_DIED`.
