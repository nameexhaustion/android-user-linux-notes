---
devices: [TB336FU]
component: Android's Storage Access Framework (ExternalStorageProvider)
status: observed
---

# Deleting an "empty" folder with deleteDocument can delete files that were just added to it

▤ Lenovo TB336FU · Android 15 (ZUI 17) · MediaTek MT6835 · Mali-G57

- **Symptom:** an app or file system layer removes a folder that it found empty, and a file that another program
  saved there a moment earlier is gone.
- **Cause:** for a folder, `deleteDocument` deletes everything inside. The Storage Access Framework has no call
  that removes a folder only if it is empty, as `rmdir` does.
- **Fix:** in the app: don't offer `rmdir` through this interface, or use the real `rmdir` where you have a
  path.

## What to do

- **If you emulate a file system** on top of the framework, refuse to remove folders with an error. Checking
  first that the folder is empty leaves a gap in which another program can add a file.
- **Renaming the folder out of the way first doesn't close the gap.** A program that already has the folder open
  can still create files in it. This was seen on the tablet.
- **If the drive has a path** under `/storage` and your app has access to all files, call `rmdir` there. The
  kernel refuses if the folder isn't empty. Some USB drives
  [have no such path](usb-drive-has-no-public-path.md).
- **If the user asks to delete a folder with its contents,** `deleteDocument` does what you want.

A document ID isn't a safe handle either. With Android's own provider it contains the path, so an old ID refers
to whatever has that name now.

## Tested on

- ▤ Lenovo TB336FU, on 29 November 2026, with a FAT32 USB stick: a file could be added after the check and after
  the rename. No folder with files in it was deleted in the test.
- That everything inside is deleted comes from Android's source.

## References

- Android's [`FileSystemProvider`](https://android.googlesource.com/platform/frameworks/base/+/refs/heads/main/core/java/com/android/internal/content/FileSystemProvider.java).

**Also searched as:** ENOTEMPTY · SAF
