---
devices: [TB336FU]
component: Android's volume manager (vold)
status: observed
---

# Ejecting a USB drive or SD card kills the Android app that has a file open on it, with SIGINT

▤ Lenovo TB336FU · Android 15 (ZUI 17) · MediaTek MT6835 · Mali-G57

- **Symptom:** you eject a USB stick or an SD card, and an app disappears along with everything that runs
  inside it.
- **Cause:** when Android unmounts a drive, it looks for processes with files open on it and sends them
  SIGINT, then stronger signals. Linux would refuse to unmount a drive in use instead.
- **Fix:** in the app: open files from removable drives only in a separate process that you can afford to lose,
  and close them when Android announces the eject.
  - **Workarounds for users:** close the drive's files in the app before you eject.

## What to do

If you develop an app that opens files on such drives, for example a terminal, an editor or a media player:

- **Open them in a service with its own `android:process`.** If your main process holds even one descriptor
  from the Storage Access Framework, Android kills the main process.
- **Files reach you in other ways too:** from another app's share menu, the clipboard or a socket. Read those in the
  separate process as well, through `acquireUnstableContentProviderClient()`.
- **Close them when Android announces the eject.** The broadcast is `ACTION_MEDIA_EJECT`.
- **Linux programs started by your app** are killed for an open file, and also for a working directory on the
  drive.
- **`StorageManager.openProxyFileDescriptor`** keeps the real descriptor in your service, and gives your other
  processes one that doesn't point at the drive. That should protect them, but it wasn't tested with a real
  eject. Such descriptors have
  [limits of their own](proxy-file-descriptors-ftruncate-enosys-vim-old-text.md).

## How to check

```sh
adb logcat -d | grep -E 'Found symlink|Sending Interrupt'
adb shell dumpsys activity exit-info <package>
```

The first command names the process and the file. The second shows `reason=2` (killed by a signal) with
status 2, which is SIGINT.

## Details

In Android's source, the signals are SIGINT, SIGTERM and SIGKILL, with five seconds between them. No app is
exempt.

## Tested on

- ▤ Lenovo TB336FU, on 28 November 2026. A USB stick was unmounted with `sm unmount` while an app held one
  file on it. Three cases ran once each: a file open in a service, the same file also mapped into memory, and
  a file open in the main process. The process died about half a second after the start each time.
- A microSD card in the same tablet: Linux programs with a file open or their working directory there were
  killed too. One that survived SIGINT got SIGTERM five seconds later.

## References

- Android's [`KillProcessesUsingPath`](https://android.googlesource.com/platform/system/vold/+/refs/heads/main/Utils.cpp)
  and [`PublicVolume.cpp`](https://android.googlesource.com/platform/system/vold/+/refs/heads/main/model/PublicVolume.cpp),
  read on 22 December 2026.

**Also searched as:** Sending Interrupt to pid · `/mnt/media_rw`
