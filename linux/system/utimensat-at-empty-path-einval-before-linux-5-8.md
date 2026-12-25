---
devices: [CPH2343]
component: Linux before 5.8, utimensat
status: workaround-tested
fixed_in: Linux 5.8
---

# utimensat with AT_EMPTY_PATH fails with EINVAL on Android's 5.4 kernels, so files keep the wrong time

📱 OPPO CPH2343 · Android 13 (ColorOS 13), kernel 5.4.254 · Snapdragon 695 · Adreno 619

- **Symptom:** a program sets a file's modification time through an open descriptor. It works on newer devices, but on this
  one the file keeps the time it was written.
- **Cause:** `utimensat` accepts `AT_EMPTY_PATH` only since Linux 5.8. Older kernels answer `EINVAL`, which is easy to
  miss if the program ignores the result.
- **Fix:** in the program: call `futimens(fd, times)`, which works on old and new kernels.

## What to do

```c
/* Fails with EINVAL before Linux 5.8: */
utimensat(fd, "", times, AT_EMPTY_PATH);

/* Works on every version: */
futimens(fd, times);
```

- **With a raw system call,** pass a null path and no flags: `syscall(SYS_utimensat, fd, NULL, times, 0)`. glibc's own
  `utimensat` refuses a null path.
- **For a descriptor opened with `O_PATH`,** `futimens` fails with `EBADF`. Use the path `/proc/self/fd/<n>` with
  `utimensat` and no flags instead (not tested here).
- **Check the result.** A cache that compares modification times otherwise takes its own copy for an outdated one,
  and loads the data again each time.

## How to check

`uname -r` shows the kernel's version. Phones and tablets keep the kernel line they were built with, so a device with a
recent Android version can still run 5.4 or older.

## Tested on

- 📱 OPPO CPH2343, in December 2026: `EINVAL` with the flag. The raw call with a null path was used as the fix.
- The limit of 5.8 comes from Linux's source and the manual page. No other old kernel was tried.

## References

- [utimensat(2)](https://man7.org/linux/man-pages/man2/utimensat.2.html): "AT_EMPTY_PATH (since Linux 5.8)"
- `do_utimes` in `fs/utimes.c` of [Linux 5.7](https://github.com/torvalds/linux/blob/v5.7/fs/utimes.c), which refuses every
  flag but `AT_SYMLINK_NOFOLLOW`, and of [Linux 5.8](https://github.com/torvalds/linux/blob/v5.8/fs/utimes.c)

**Also searched as:** Invalid argument · mtime · timestamp · kernel 4.19
