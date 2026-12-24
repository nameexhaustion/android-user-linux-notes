---
devices: [YLE-W09, CPH2343]
component: Linux casefold directories on f2fs, set from an Android app
status: workaround-tested
---

# Case-insensitive folders for Wine or Samba inside an Android app

▤ Honor YLE-W09 · Android 17 (MagicOS 11), kernel 6.12.58<br>
📱 OPPO CPH2343 · Android 13 (ColorOS 13), kernel 5.4

- **Symptom:** Windows programs expect `Readme.txt` and `README.TXT` to be the same file. On Linux and Android they are two, so
  Wine or a file server has to search the whole folder for a name in another case.
- **Cause:** folders tell upper and lower case apart by default. The Linux kernel can ignore
  case in a folder by itself. On the devices tested, an ordinary app may turn this on for folders in its private storage,
  without root.
- **Fix:** in the app: set the casefold flag on the folder while it is still empty, before you copy anything into it.

## What to do

With `chattr` from e2fsprogs, in a Linux environment that runs as the app:

```sh
mkdir drive_c
chattr +F drive_c
```

In a program, on a directory opened with `O_RDONLY | O_DIRECTORY`:

```c
#include <linux/fs.h>
#include <sys/ioctl.h>

int flags = 0;
if (ioctl(fd, FS_IOC_GETFLAGS, &flags) == 0) {
    flags |= FS_CASEFOLD_FL;
    if (ioctl(fd, FS_IOC_SETFLAGS, &flags) != 0) { /* not supported here: keep going without it */ }
}
```

- **Only an empty folder accepts the change.** Otherwise it fails with "Directory not empty". The same goes for turning it off.
- **New subfolders inherit it.** A folder moved in from elsewhere keeps its own setting. To convert an existing tree, create a new
  folder with the flag, create the subfolders in it and copy the files. Don't move whole folders.
- **Names keep the case they were created with,** and `ls` shows them that way. Two names that differ only in case can't exist
  together, so copying a Linux source tree with such names loses files or fails.
- **Expect it to fail on some devices.** The kernel, the storage's format and Android's SELinux rules must all allow
  it.

## How to check

```sh
lsattr -d drive_c                 # shows an F
touch drive_c/Readme.TXT
ls drive_c/readme.txt             # finds it
```

## Details

Letters outside ASCII work too: a folder named `ÄB` was found as `äb`.

Wine's source checks a folder for this flag and then skips its own search for names in another case. That was read, not
measured.

## Tested on

- YLE-W09, on 23 December 2026: everything above with `chattr`, on f2fs in the app's private storage.
- CPH2343 and a tablet with Android 16 (model not recorded), in October 2026: setting the flag as an app, and finding names in
  another case. Both use f2fs.
- Neither Wine nor Samba was run on such a folder. Shared storage under `/sdcard` wasn't tried.

**Also searched as:** `EXT4_CASEFOLD_FL` · Wine prefix
