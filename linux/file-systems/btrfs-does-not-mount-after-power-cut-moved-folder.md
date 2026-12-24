---
component: Linux btrfs, log replay
status: fixed-upstream
fixed_in: "Linux 6.19 (266273eaf4d9); 6.12.64 (d478f50727c3) and 6.18.3"
---

# A btrfs drive no longer mounts after a power cut: "invalid nlink: has 2 expect no more than 1 for dir"

Linux 6.12.0 · btrfs

- **Symptom:** after a crash or power cut, a btrfs file system can't be mounted. The kernel log says `corrupt
  leaf` and `invalid nlink: has 2 expect no more than 1 for dir`.
- **Cause:** a folder was moved, and a new file took its old name and was synced. Btrfs notes such changes in a
  log that it replays at the next mount. The log then puts the folder in two places, and btrfs refuses the
  result.
- **Fix:** fixed in Linux 6.19, 6.18.3 and 6.12.64.

## What to do

1. Update the kernel before it happens. If you build your own, apply the commit under References.
   The [patches for LKL](../../projects/lkl.md) in this repository are for Linux 6.12.0 and don't include this fix.
2. **If a drive already fails to mount,** make an image of it first, and work on a copy. Whether a fixed kernel
   can then mount it wasn't tested, and neither was any repair command.

## How to check

`sudo dmesg | grep -i btrfs` after the failed mount shows the message above. Other faults can cause a corrupt
leaf too, so look for the `invalid nlink` part.

On a spare disk image in a virtual machine, these steps reproduce it:

1. Make the folders `a/dir1`, `b` and `c`, and run `sync`.
2. Move `a/dir1` to `b/dir1`.
3. Create a *file* named `a/dir1` and `fsync` it.
4. Move that file to `c/file` and `fsync` it again.
5. Cut the power, then mount the image.

## Tested on

- Linux 6.12.0's own file system code, run in an ordinary program (Linux Kernel Library behind FUSE) on an
  x86-64 computer, 22 December 2026. Ending that program by force stood for the power cut. The mount failed on
  6.12.0 and worked on 6.12.122.
- An ordinary kernel mount, a real power cut and a physical drive weren't tested.
- Kernel series other than 6.12 and 6.18 weren't checked for the fix.

## See also

[A shortened file that gets its old size back](btrfs-truncated-file-returns-to-old-size-after-power-cut.md),
another fault in the same log.

## References

- Linux: [266273eaf4d9](https://git.kernel.org/linus/266273eaf4d99475f1ae57f687b3e42bc71ec6f0), "btrfs: don't
  log conflicting inode if it's a dir moved in the current transaction", and its [6.12
  backport](https://git.kernel.org/stable/c/d478f50727c3ee46d0359f0d2ae114f70191816e).

**Also searched as:** BTRFS critical · `open_ctree failed` · tree-log · won't mount
