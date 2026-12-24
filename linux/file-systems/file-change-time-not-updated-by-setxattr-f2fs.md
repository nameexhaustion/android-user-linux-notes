---
devices: [CPH2343]
component: f2fs in Linux before 6.6
status: workaround-tested
fixed_in: Linux 6.6. Some Android kernel branches have the change in older versions.
---

# setxattr doesn't update a file's change time (ctime) on f2fs, so caches keep old attributes

📱 OPPO CPH2343 · Android 13 (ColorOS 13), kernel 5.4.254 · Snapdragon 695 · Adreno 619

- **Symptom:** a program that watches a file's change time misses changes to its extended attributes. A cache keyed
  on that time returns old values.
- **Cause:** before Linux 6.6, f2fs set the change time in `setxattr` only when an access list changed the file's
  mode. Most Android devices keep app data on f2fs. ext4 updates the time on every change.
- **Fix:** fixed in Linux 6.6, and in some of Android's older kernel branches. In a program: change the file's
  owner to the same owner after `setxattr`, or don't rely on the change time.

## What to do

- **After each `setxattr`,** call `chown` with the owner and group the file already has. That updates the change time.
- **For a set-user-ID or set-group-ID file,** call `chmod` with the same mode instead, because `chown` clears those
  bits.
- **Or keep a version number** of your own with the cached value.

## How to check

```sh
touch file; stat -c %z file; sleep 1
setfattr -n user.test -v 1 file; stat -c %z file
```

With this fault, both times are the same.

## Details

xp stores each file's Linux owner and mode in an extended attribute and
cached them by change time. On this phone `chmod` then undid a `chown`, and a file's link count stayed at its old value.
The extra `chown` fixed both.

Android's kernel branches differ. On 22 December 2026, `android12-5.10-lts` and `android13-5.15-lts` had the
unconditional update, and `android12-5.4-lts` and `android13-5.10-lts` didn't.

## Tested on

- 📱 OPPO CPH2343, in October 2026.

## References

- `fs/f2fs/xattr.c` in [Linux 6.6](https://github.com/torvalds/linux/blob/v6.6/fs/f2fs/xattr.c), which updates the time
  on every change, and in [Linux 6.5](https://github.com/torvalds/linux/blob/v6.5/fs/f2fs/xattr.c), which doesn't.
- Linux: [commit 8874ad7dae8d](https://git.kernel.org/linus/8874ad7dae8d91d24cc87c545c0073b3b2da5688), the fix.

**Also searched as:** user.xattr · stale cache
