---
devices: [TB336FU]
component: Android's USB host API
status: workaround-tested
---

# Android takes a USB drive back as soon as an app calls releaseInterface(), and the next claim fails

▤ Lenovo TB336FU · Android 15 (ZUI 17) · MediaTek MT6835 · Mali-G57

- **Symptom:** an app that drives a USB stick itself lets go of it for a moment, to restart or to hand it to
  another of its processes. Android mounts the stick within about a second, and the app can't take it again.
- **Cause:** `UsbDeviceConnection.releaseInterface()` also gives the interface back to the kernel's own storage
  driver.
- **Fix:** in the app: close the connection without calling `releaseInterface()`. Call it only when you want to
  give the drive back to Android.

## What to do

| You want to | Call |
|---|---|
| Hand the drive to your own next process, or check whether it is free | `close()` only |
| Give the drive back to Android | `releaseInterface()`, then `close()` |

After `close()` alone, the drive has no driver. It stays unusable for Android until someone gives it back or you
plug it in again, so make sure your app picks it up. Giving a drive back can also
[go wrong on Android's side](usb-drive-stuck-after-app-gives-it-back.md).

**Taking the drive also unmounts it at once.** Android's volume disappeared within 0.3 seconds of the claim, and no
notification was recorded. Ask the user to finish copying before your app claims a drive.

## Details

xp can pass USB drives to Ubuntu programs. It claimed and released the interface at startup to see whether it was
free. It then lost the drive to Android in most cases. The change was to leave out the
release:

| Drive taken back after | With `releaseInterface()` | With `close()` only |
|---|---:|---:|
| the app was killed | 1 of 5 | 6 of 6 |
| the app was updated | 0 of 2 | 2 of 2 |

## Tested on

- ▤ Lenovo TB336FU, on 20 December 2026, with a SanDisk stick formatted as FAT32. A file written and synced
  beforehand was intact in every run.
- Android's main branch still worked this way on 22 December 2026.

## References

- Android's [`release_interface`](https://android.googlesource.com/platform/frameworks/base/+/refs/heads/main/core/jni/android_hardware_UsbDeviceConnection.cpp),
  which asks the kernel to reconnect its driver.

**Also searched as:** claimInterface · usb-storage · `USBDEVFS_CONNECT` · `USBDEVFS_DISCONNECT`
