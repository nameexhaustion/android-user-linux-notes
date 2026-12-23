---
component: "/etc/localtime in a Linux environment on Android"
status: observed
---

# Linux programs in an Android app show the wrong time: UTC instead of local time

Linux environments on Android

- **Symptom:** the clock, file times and logs in the Linux environment are off by a fixed number of hours. The minutes
  are right.
- **Cause:** the clock comes from Android's kernel, but the time zone comes from the Linux image, which is set to UTC.
- **Fix:** in the app that hosts the Linux environment: make `/etc/localtime` a link to Android's time zone. Built; no
  test was recorded.
  - **Workarounds for users:** run `sudo dpkg-reconfigure tzdata` on Debian and Ubuntu.

## What to do

1. Read Android's zone with `TimeZone.getDefault().getID()`, for example `Europe/Berlin`.
2. Check that `/usr/share/zoneinfo/<zone>` exists in the Linux system. It won't if `tzdata` isn't installed, or for a
   zone such as `GMT+05:30`. Then change nothing.
3. Create the link under another name and rename it to `/etc/localtime`.
4. If `/etc/timezone` exists, write the zone's name into it. Some programs read that file.
5. Do the same when Android sends `ACTION_TIMEZONE_CHANGED`. The new zone is in `Intent.EXTRA_TIMEZONE`.
6. Replace only UTC or a zone that you have written yourself, so that a user's own choice stays.

Running programs can follow. glibc looks at `/etc/localtime` again on calls to `localtime()`, unless `TZ` is set.
Programs with their own time code may need a restart.

## How to check

```sh
date; readlink /etc/localtime
adb shell getprop persist.sys.timezone
```

## Tested on

- The Ubuntu image that xp uses, on 19 October 2026. The device wasn't recorded.
