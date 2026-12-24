---
devices: [CPH2343]
component: Android shared storage
status: reproduced
---

# Moving a file from Download to Android/data copies it instead of renaming it

📱 OPPO CPH2343 · Android 13 (ColorOS 13), kernel 5.4 · Snapdragon 695 · Adreno 619, Qualcomm driver 512.530

- **Symptom:** moving a large file between `Download` and an app's folder in `Android/data` takes seconds, although
  both are on the same storage. A program that calls `rename()` itself gets `EXDEV` ("Invalid cross-device link").
- **Cause:** `Android/data` and `Android/obb` are separate mounts. They bypass the media provider's file system that
  serves the rest of shared storage, and the kernel never renames across mounts.
- **Fix:** in the app: put temporary files in the folder where the finished file will go, then rename.

## What to do

Many programs download to a temporary folder and rename at the end, so that nobody sees half a file. Across these two places
the rename becomes a copy, and other programs can see the file before it is complete. To keep the last step
atomic:

1. Create the temporary file next to its destination.
2. If it has to come from the other side, copy it to a temporary name there, `fsync` it, then rename.

## Details

Moving a 1 GB file with `mv`:

| Move | Time | Inode |
|---|---:|---|
| `Download` → `Android/data/<package>/files` | 1,774 ms | Changed: a copy |
| `Android/data/<package>/files` → `Download` | 1,880 ms | Changed: a copy |
| `Download` → `Download/sub` | 116 ms | Kept: a rename |

## Tested on

- 📱 OPPO CPH2343, Android 13, with `mv` in `adb shell`, not from an app.

**Also searched as:** mv slow · atomic rename
