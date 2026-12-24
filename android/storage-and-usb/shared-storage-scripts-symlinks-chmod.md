---
devices: [CPH2343, TB336FU]
component: Android shared storage (MediaProvider's FUSE file system)
status: workaround-tested
---

# Scripts, symlinks and chmod don't work in Android's shared storage or on an SD card

📱 OPPO CPH2343 · Android 13 (ColorOS 13), kernel 5.4 · Snapdragon 695 · Adreno 619, Qualcomm driver 512.530<br>
▤ Lenovo TB336FU · Android 15 (ZUI 17) · MediaTek MT6835 · Mali-G57

- **Symptom:** in `/storage/emulated/0` (`/sdcard`) or on a microSD card, `./script.sh` and `ln -s` fail with
  "Permission denied". `chmod` reports success and changes nothing.
- **Cause:** apps see these folders through a file system that Android's media provider runs. It is mounted
  `noexec` and has no links, sockets or Unix permissions of its own.
- **Fix:** in the app: keep programs, build trees and sockets in the app's private storage, and use shared storage
  for documents and media only.
  - **Workarounds for users:** run a script as `sh script.sh`, and clone or unpack projects in the Linux home folder.

## What to do

| What a program tries | Shared storage (CPH2343) | exFAT microSD card (TB336FU) |
|---|---|---|
| `./script.sh` | `EACCES` | Refused |
| `sh script.sh` | Works | Works |
| `ln -s` | `EACCES` | `EACCES` |
| `ln`, `mkfifo`, a Unix socket | Not tried | `EACCES` |
| `chmod`, `chown` | Not tried | Returns success, changes nothing |
| Two names that differ only in case | Not tried | One file |
| Create, read, write, `mkdir`, rename | Works | Works, `git init` and a commit too |

On the card, the app's own folder (`Android/data/<package>/files`) had the same limits as the card's root.

A program that checks for these features should test the folder it is about to use. A successful `chmod` proves
nothing here: read the mode back.

**Other apps' files.** Without All files access, Android shows an app only the files it made itself in `Download`,
not a browser's downloads. After you uninstall and reinstall the app, its old files stay on the device, but it no longer
sees them. This follows Android's
[scoped storage](https://developer.android.com/training/data-storage#scoped-storage) rules; we have no test run
to show for it.

## How to check

```sh
grep -E ' /storage/' /proc/self/mounts
```

Look for `fuse` and `noexec`. `stat -f` on the folder reports the type `fuseblk`.

## Tested on

- 📱 OPPO CPH2343, Android 13: shared storage, with All files access.
- ▤ Lenovo TB336FU, Android 15, on 27 November 2026: a 128 GB exFAT card. The card's root was tried with All files
  access, the app's own folder without it.

## References

- AOSP: [Storage and FUSE](https://source.android.com/docs/core/storage/scoped)

**Also searched as:** symlink · `MANAGE_EXTERNAL_STORAGE` · git clone
