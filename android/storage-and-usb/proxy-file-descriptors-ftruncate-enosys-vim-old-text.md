---
devices: [TB336FU, YLE-W09]
component: Android's proxy file descriptors (AppFuse)
status: observed
---

# ftruncate fails with ENOSYS on openProxyFileDescriptor files, and vim can leave old text at the end

▤ Lenovo TB336FU · Android 15 (ZUI 17) · MediaTek MT6835 · Mali-G57<br>
▤ Honor YLE-W09 · Android 16 (MagicOS 10) · Snapdragon 8 Gen 5 · Adreno 829

- **Symptom:** a program can't shorten a file that an Android app opened for it with
  `StorageManager.openProxyFileDescriptor`. Most programs report an error. `vim` with `backupcopy=yes` reports
  none, and the end of the old text stays in the file.
- **Cause:** Android serves these files through a small file system of its own, AppFuse. It has no operation
  for changing a file's size, so `ftruncate` returns `ENOSYS`.
- **Fix:** in the app: pass on the document provider's own descriptor where you can. Where you can't, do the
  shortening in the process that serves the file.
  - **Workarounds for users:** save to a new file instead of shortening the old one.

## What to do

**If you develop such an app:**

1. **Try the provider's descriptor first.** For a USB stick, Android's own provider returned a descriptor of the
   real file on the drive, which supports `ftruncate` and `mmap`. The drawback is that
   [an eject kills the process that holds it](apps-killed-when-usb-drive-is-ejected.md).
2. **If you need the proxy,** do the shortening in the process that serves it, on the real file.
3. **Append there too.** `O_APPEND` works within one opened descriptor. If the file has been opened twice, each
   overwrites what the other appended.

**If you use one,** set `:set backupcopy=no` in `vim`, so that it writes a new file. This setting
wasn't tested on Android.

## What fails and what works

| Fails | Works |
|---|---|
| `dd of=`, `truncate`, `rsync --inplace` | `cp`, `tar`, `sed -i`, plain `rsync`, shell `>` |
| SQLite's truncate journal, and `VACUUM` in WAL mode | SQLite's default journal |

This comes from the system calls each program makes, recorded on Linux.

## Other limits of these descriptors

| Operation | Result |
|---|---|
| Opening it again through `/proc/self/fd/<n>` or `/dev/stdout` | `EACCES` |
| `fstatfs`, `fstatvfs` | `ENOSYS` |
| The file's size, after another descriptor changed it | up to 10 s old. `statx` with `AT_STATX_FORCE_SYNC` returns the new one |
| Reading data that is already cached, after the drive or the serving process has gone | still succeeds |
| Any other use after the serving process has died | `ENOTCONN` |

Small writes are also [slow](proxy-file-descriptors-slow-small-writes.md).

## How to check

Call `ftruncate` with the file's present size. It should do nothing, but returns `ENOSYS` here.

## Tested on

- ▤ Lenovo TB336FU, kernel 5.15, in December 2026: `ftruncate`, appending, the age of the size, and opening
  again.
- ▤ Honor YLE-W09, in November 2026: the dead serving process.
- The `vim` fault was reproduced on Linux by making `ftruncate` return `ENOSYS`, not on a tablet. The file held
  `old-long-content` and was saved as `q`. It then read `q`, a line break and `d-long-content`.

## References

- [`StorageManager.openProxyFileDescriptor`](https://developer.android.com/reference/android/os/storage/StorageManager)
  in Android's reference.
- AOSP: [FuseBridgeLoop.cc](https://android.googlesource.com/platform/system/core/+/refs/heads/main/libappfuse/FuseBridgeLoop.cc) has no case for changing a file's
  size and answers "not implemented".

**Also searched as:** Transport endpoint is not connected
