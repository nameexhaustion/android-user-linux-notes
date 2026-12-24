---
component: Android's memory callbacks (ComponentCallbacks2)
status: observed
---

# onTrimMemory(TRIM_MEMORY_RUNNING_LOW) and onLowMemory are never called on Android 14 and later

Android 14 and later (API 34) · from Android's documentation, no trial on a device recorded

- **Symptom:** an app frees its caches when Android reports low memory. On Android 14 and later it keeps them while it
  is on the screen, and can be killed without a warning.
- **Cause:** since API level 34, Android doesn't send the three `TRIM_MEMORY_RUNNING_…` levels and never calls
  `onLowMemory()`. The app hears only that its windows were hidden or that it went to the background.
- **Fix:** in the app: check the free memory yourself while you hold memory you could give back.

## What to do

1. Keep `onTrimMemory()` for `TRIM_MEMORY_UI_HIDDEN` and `TRIM_MEMORY_BACKGROUND`. Android still sends those two.
2. While the app holds a cache it could free, call `ActivityManager.getMemoryInfo()` every 5 to 20 seconds and compare
   `availMem` with `totalMem`. Stop checking when there is nothing to free.
3. Use two limits, so that the app doesn't free and refill all the time. xp frees below 10% and goes back to normal
   above 12.5%.
4. Better still, keep caches small enough that you don't need the warning.

## Tested on

- The levels were checked in Android's documentation on 23 December 2026.
- xp uses the check in step 2 for spare graphics buffers. Its limits were chosen, not measured, and no test under real
  memory pressure is on record.

## References

- [ComponentCallbacks2](https://developer.android.com/reference/android/content/ComponentCallbacks2): "Apps are not
  notified of this level since API level 34"
- [ComponentCallbacks.onLowMemory](https://developer.android.com/reference/android/content/ComponentCallbacks#onLowMemory()):
  "Since API level 34 this is never called"

**Also searched as:** `TRIM_MEMORY_RUNNING_CRITICAL` · `TRIM_MEMORY_RUNNING_MODERATE`
