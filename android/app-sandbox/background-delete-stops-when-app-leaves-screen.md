---
component: Android cached-app freezer
status: observed
---

# Long background work, such as deleting many files, stops when the app leaves the screen

Android

- **Symptom:** the user starts a big delete or copy, then switches to another app. The work stops and may never finish.
  In our case tens of gigabytes stayed on the device.
- **Cause:** about a minute after the last window is gone, Android can freeze an app that has nothing declared
  to keep it running. A plain background thread doesn't count.
- **Fix:** in the app: run the work in a job (`JobService`) or a foreground service, and make it able to resume.
  The job is in use in xp, but its effect wasn't measured.
  - **Workarounds for users:** keep the app on the screen until the work is done.

## What to do

1. **Record the work before you start it.** For a delete, rename the folder to a name that means "delete me".
   The rename is quick, and the app can find the folder again after a restart.
2. **Schedule a job** that deletes what it finds.
3. **When Android calls `onStopJob()`,** stop the thread and return `true`, so that Android runs the job again.
4. **At app start,** look for leftovers and schedule the job again.

Use a foreground service instead when the user is waiting for the result.

## How to check

Start the work, press Home and wait two minutes. Then compare the free space, or the job's log, twice.

## Tested on

- Seen on 15 October 2026. The device wasn't recorded.

## References

- [JobService](https://developer.android.com/reference/android/app/job/JobService)
- [Processes and app lifecycle](https://developer.android.com/guide/components/activities/process-lifecycle)
- Related: [timers and waits after a freeze](epoll-wait-eintr-after-app-was-frozen.md)

**Also searched as:** cached app freezer · delete stops
