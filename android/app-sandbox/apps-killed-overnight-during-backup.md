---
devices: [TB710FU]
component: Android backup service
status: observed
---

# Dozens of unrelated Android apps are killed within seconds overnight, foreground services included

▤ Lenovo TB710FU · Android 16 · Snapdragon 8 Gen 3

- **Symptom:** in the morning, apps you left running are gone. About 60 processes of unrelated apps died
  within the same seven seconds, along with three apps that had a foreground service.
- **Cause:** most likely a backup pass. Android can kill an app when it finishes backing it up, even if
  the app has a foreground service. Which backup service was running is unknown.
- **Fix:** in the app: set `android:allowBackup="false"` if you can do without cloud backup. No later night
  was checked to confirm that it stops these exits.

## What to do

**If you develop the app,** set this in the manifest:

```xml
<application android:allowBackup="false" …>
```

The app's data is then no longer backed up to the cloud. Transfers from one device to another can still
copy it: Android's [Auto Backup guide](https://developer.android.com/identity/data/autobackup) explains
the difference.

**To keep backups on Android 16 or later,** you can opt out of restricted mode instead. Set the property
`PackageManager.PROPERTY_USE_RESTRICTED_BACKUP_MODE` to false in the manifest, as the same guide describes. By
Android's source, an app outside restricted mode isn't killed after a backup. This wasn't tested.

**If you only use the app,** compare the exit times as below, so that you report the right fault.

## How to check

Compare exit times across packages, not only in your own app. This lists the recorded exits of all apps
in order of time:

```sh
adb shell dumpsys activity exit-info |
  awk '/timestamp=/ {t = $1 " " $2} /process=/ {$1 = $1; print t, $0}' | sort
```

Look at the minute in which your app died:

| What the list shows | Likely fault |
|---|---|
| Many unrelated packages within a few seconds, all `SIGNALED` with `status=9` | Something killed apps across the system, as here |
| Only your app at that time | A fault in your app, or a kill aimed at it |
| `LOW_MEMORY`, or a description that names a cleaner | Memory pressure or the maker's cleaner |

Then see whether a backup was running. `adb shell dumpsys batterystats --history` shows a wake lock
named `*backup*`, which here moved from app to app just before the exits.

To see how your app reacts to a backup, run `adb shell bmgr backupnow <package>` and read its exit
history again. This can kill the app. With `allowBackup="false"` the answer should be
`Backup is not allowed`.

## Details

**What died.** Exits came about 100 ms apart. Besides the three apps, they included theme and icon
overlays, Android's wallpaper backup, idle apps that had started a moment before, and the Lenovo launcher,
which was running. The three apps died at 0, 1.63 and 3.28 seconds, and every program they had started
died with them.

**What the records say.** Android's
[exit history](https://developer.android.com/reference/android/app/ApplicationExitInfo) gave each of the
three apps the reason `SIGNALED`, signal 9 (`SIGKILL`), importance 125 (a foreground service) and no
description. Low-memory and cleaner kills on this tablet usually carry a description. Some processes in
the burst showed 0 for memory, but Android can
[report 0 when it has no sample](https://developer.android.com/reference/android/app/ApplicationExitInfo#getRss()).

**Why a backup can kill an app.** In
[Android 16's backup agent manager](https://android.googlesource.com/platform/frameworks/base/+/refs/tags/android-16.0.0_r1/services/backup/java/com/android/server/backup/BackupAgentConnectionManager.java#196),
disconnecting from an app can end its process if the backup ran in restricted mode. The code spares
system processes, but doesn't look for a foreground service. The guide says
backups skip apps that run in the foreground, without saying whether a foreground service counts.

**The mechanism on demand.** A short report from the day of the exits says that `bmgr backupnow`
reproduced the kill: signal 9 and no description, as in the night. With `allowBackup="false"`, the command
answered `Backup is not allowed`, and nothing was started or killed. This shows that a backup can kill an
app this way. It doesn't show that a backup caused the exits that night.

**It may recur.** Kills of one Qualcomm voice wake-up package with the same record appeared on most days,
at about the same time in the morning.

**Which backup it was.** The queue for full backups still held the times at which the three apps were
installed, which speaks against Google's daily backup. Lenovo's own backup services are also registered
on this tablet.

## Tested on

- ▤ Lenovo TB710FU, Android 16. One night, 17 October 2026, on one tablet. On the other days only the
  Qualcomm package's exits were noted, not whether other apps died.
- "About 60" counts processes. The number of packages wasn't recorded, nor which apps survived, so this
  isn't evidence that every app died.
- The output of the `bmgr` test wasn't kept.

**Also searched as:** apps closed overnight · apps killed at night
