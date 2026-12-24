---
component: Linux btrfs, log replay
status: fixed-upstream
fixed_in: "Linux 7.0 (5254d4181add); 6.12.114 (91990732ec4c) and 6.18.24"
---

# An emptied file has its old size again after a power cut on btrfs, although it was synced

Linux 6.12.0 · btrfs

- **Symptom:** a program empties a file and calls `fsync`, which succeeds. After a power cut the file has its
  old size again.
- **Cause:** a hard link to the file was made afterwards, and its folder was synced. That wrote a second note
  about the file to btrfs's log, and at the next mount the new size of zero was ignored.
- **Fix:** fixed in Linux 7.0, 6.18.24 and 6.12.114.

## What to do

Update the kernel. If you build your own, apply the commit under References.
The [patches for LKL](../../projects/lkl.md) in this repository are for Linux 6.12.0 and don't include this fix.

This matters to programs that empty a file to mark its contents as used up, such as a journal or a queue, and
that also make hard links.

## How to check

On a spare btrfs disk image in a virtual machine:

1. Write 64 KiB to `dir/foo` and run `sync`.
2. Truncate `dir/foo` to 0 and `fsync` it.
3. Make a hard link `dir/bar` to it, and `fsync` the folder `dir`.
4. Cut the power, mount the image and look at the size of `dir/foo`. It must be 0. With the fault it is 65,536.

## Tested on

- Linux 6.12.0's own file system code, run in an ordinary program (Linux Kernel Library behind FUSE) on an
  x86-64 computer, 22 December 2026. Ending that program by force stood for the power cut. It failed on 6.12.0
  and passed on 6.12.122.
- Only the size was checked, not what the file then contains.
- An ordinary kernel mount, a real power cut and a physical drive weren't tested.
- Kernel series other than 6.12 and 6.18 weren't checked for the fix.

## See also

[A btrfs drive that no longer mounts after a power cut](btrfs-does-not-mount-after-power-cut-moved-folder.md),
another fault in the same log.

## References

- Linux: [5254d4181add](https://git.kernel.org/linus/5254d4181add9dfaa5e3519edd71cc8f752b2f85), "btrfs: fix zero
  size inode with non-zero size after log replay", and its [6.12
  backport](https://git.kernel.org/stable/c/91990732ec4ce5c09361d498c6d621f5a76ee1f2).

**Also searched as:** `i_size` · tree-log
