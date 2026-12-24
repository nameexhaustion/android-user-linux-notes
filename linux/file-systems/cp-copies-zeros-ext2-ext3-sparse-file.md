---
component: Linux ext4 driver, ext2 and ext3 file systems
status: fixed-upstream
fixed_in: "Linux 7.4 (aed43f47e1ed); 6.12.117 (6b0df768ac5e) and 6.18.63"
---

# `cp` makes a copy full of zeros on an ext2 or ext3 drive

Linux 6.12.0 · ext2 and ext3, which Linux usually mounts with its ext4 driver

- **Symptom:** you copy a file with gaps, such as a disk image, soon after it was written. The copy has the
  right size, but parts of it, or all of it, are zeros. `cp` reports no error, and the original is fine.
- **Cause:** `cp` asks the kernel where the file has data (`SEEK_DATA`). For data that isn't on the drive yet,
  the ext4 driver answers "a gap" on ext2 and ext3, and `cp` skips it.
- **Fix:** fixed in Linux 7.4, 6.18.63 and 6.12.117.
  - **Workarounds for users:** run `sync` before you copy such a file. This follows from the cause and wasn't tested.

## What to do

1. Update the kernel. If you build your own, apply the commit under References.
2. Compare important copies with the original: `cmp original copy`.
3. Make a wrong copy again. The original isn't damaged.

Other programs that ask for a file's data areas, for backups for example, can be affected in the same way.

## How to check

Use a new disk image, never a drive with data on it. This test is from the fix's own description, and `mnt` is
an empty folder:

```sh
truncate -s 1G img && mkfs.ext3 -F img && sudo mount -t ext4 img mnt
echo | sudo dd of=mnt/src bs=1 count=1 seek=64K
sudo install mnt/src mnt/dst
sudo cmp mnt/src mnt/dst
```

`differ: char 65537` means that the fault is there.

## Details

In our test, a file of 1 MiB had 7 bytes written at 64 KiB. `SEEK_DATA` found no data at all, and `cp` made a
file of zeros. No crash or power cut is needed.

Ext4 file systems aren't affected as long as their files use extents, the default. Ext2 and ext3 files use the
older block lists.

## Tested on

- Linux 6.12.0's own file system code, run in an ordinary program (Linux Kernel Library behind FUSE) on an
  x86-64 computer, 22 December 2026. Ext3 failed on 6.12.0 and passed on 6.12.122.
- An ordinary kernel mount and a physical drive weren't tested. That ext2 behaves the same comes from the fix's
  description.
- Kernel series other than 6.12 and 6.18 weren't checked for the fix.

## References

- Linux: [aed43f47e1ed](https://git.kernel.org/linus/aed43f47e1edeee1454eea86006a8c09480e5ed3), "ext4: don't
  report delalloc data as a hole on indirect-mapped inodes", and its [6.12
  backport](https://git.kernel.org/stable/c/6b0df768ac5e3442b6f019bc239ddfac8e98f70a).

**Also searched as:** ENXIO · sparse file · delayed allocation · fiemap
