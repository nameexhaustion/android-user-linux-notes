---
devices: [SM-S731B]
component: Android's ContentService and programs started with app_process
status: observed
---

# A ContentObserver never fires in a helper started from adb shell with app_process

📱 Samsung SM-S731B · Android 17 (One UI 9)

- **Symptom:** a helper started over adb registers a `ContentObserver`. No exception is thrown, and reading the
  value works, but `onChange` is never called.
- **Cause:** Android ignores the registration and logs `Failed to find PID`. Going by that message, it looks for an app
  process behind the caller, and a program started from the shell isn't one.
- **Fix:** in the app that owns the data: let the helper register a Binder callback with its content provider
  (tested only within one process). For a provider you can't change, none known.

The fault is easy to miss: a new session reads the right value at its start, and only later changes are lost.

## What to do

**In the app's provider:**

1. Accept the helper's callback in `ContentProvider.call()`. The helper passes it with `Bundle.putBinder()`.
2. Check the caller. `Binder.getCallingUid()` is 2000 for the adb shell. Refuse everyone else.
3. Watch the callback with `linkToDeath()`, and forget it when the helper ends.
4. At each change, call it with `IBinder.FLAG_ONEWAY`, so that a slow helper can't hold up the app. Send no data,
   only "something changed".

**In the helper:**

1. Register first and read the value afterwards. In the other order, a change in between is lost.
2. At each notice, read the value again. Combine notices that are still waiting into one read, but allow another read
   if a notice arrives during one.
3. Register again if the app's process ends. Limit the retries, or the helper keeps restarting an app that Android
   wants to stop.

**If the provider belongs to someone else,** reading the value again every few seconds is the obvious way out. It
wasn't tried here.

## How to check

```sh
adb logcat -d -s ContentService:W
adb shell dumpsys content
```

With this fault, the first command shows `Failed to find PID` for the helper's process id, and the second doesn't
list the helper among the observers. Look at the system's log: the helper's own log shows nothing wrong.

## Tested on

- 📱 Samsung SM-S731B, 19 December 2026: every registration that xp's helper made with app providers was
  refused. This was read once, from one running session.
- System settings such as `Settings.Global` weren't tried.
- Other makers' devices weren't checked, so it isn't known whether all of Android does this or only Samsung's.
- The callback passed a test on the same phone, once as the shell user and once as the app. Each time both ends ran
  in **one process**, and the end of the helper was simulated. A run between a real helper and a real app isn't recorded.

**Also searched as:** registerContentObserver · onChange not called · notifyChange · shell uid 2000
