---
devices: [TB336FU]
component: Android storage volumes (vold)
status: workaround-tested
---

# USB stick is missing under /storage although Android has mounted it

▤ Lenovo TB336FU · Android 15 (ZUI 17) · MediaTek MT6835 · Mali-G57

- **Symptom:** Android shows a USB stick, but apps and file tools that use paths find no folder for it,
  even with All files access. A microSD card does have a folder.
- **Cause:** Android mounted the stick without making it visible to apps. That is Android's own rule: except for the
  primary storage, it shows apps only removable drives that the device maker marks as adoptable, and it tells
  makers not to mark USB drives. Lenovo's settings weren't read.
- **Fix:** in the app: use the Storage Access Framework for USB drives.
  - **Workarounds for users:** open the stick through Android's file picker.

## What to do

For app developers:

1. Start
   [`ACTION_OPEN_DOCUMENT_TREE`](https://developer.android.com/training/data-storage/shared/documents-files)
   and let the user pick the drive.
   [`EXTRA_INITIAL_URI`](https://developer.android.com/reference/android/provider/DocumentsContract#EXTRA_INITIAL_URI)
   can open the picker at the drive.
2. Keep the permission with `takePersistableUriPermission`.
3. A file opened this way is a normal file descriptor from the kernel's own filesystem, so you can read and
   write it as usual.

For users: choose the drive in the app's **Open folder** dialog, if it has one.

## How to check

`adb shell dumpsys mount` lists the volumes. With this fault the stick has `mountFlags=0` and only an
internal path under `/mnt/media_rw/`. The microSD card has `VISIBLE_FOR_WRITE` and a path under `/storage/`.

## Tested on

- ▤ Lenovo TB336FU, Android 15, with a FAT32 stick and an exFAT microSD card, so the test doesn't separate
  the kind of drive from its filesystem.
- **Other makers differ.** On an Honor MagicPad 4 (YLE-W09), MagicOS did give a FAT stick a folder under `/storage/`.
  Whether an app can read it there wasn't checked. So the first removable drive under `/storage/` isn't always the
  SD card.
- For the speed of such drives see
  [slow USB writes](../../devices/lenovo/lenovo-tb336fu.md).

## References

- AOSP: [StorageManagerService](https://android.googlesource.com/platform/frameworks/base/+/refs/heads/android15-release/services/core/java/com/android/server/StorageManagerService.java)
  (`onVolumeCreatedLocked`)
- Android: [Adoptable storage](https://source.android.com/docs/core/storage/adoptable)

**Also searched as:** flash drive · OTG
