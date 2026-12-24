---
component: Linux ext4 driver without a journal
status: fixed-upstream
fixed_in: "Linux 7.0 (1308255bbf84); 6.12.80 (f8f7f9ed8846) and 6.18.21"
---

# Data is gone after a power cut although `fsync` succeeded, on ext2 or on ext4 without a journal

Linux 6.12.0 · ext2, and ext4 made without a journal

- **Symptom:** a program appends to a file and calls `fsync`, which succeeds. After a power cut or after pulling
  the drive, the file is shorter than it was.
- **Cause:** without a journal, `fsync` wrote the data but not always the record of the file's new size.
- **Fix:** fixed in Linux 7.0, 6.18.21 and 6.12.80.
  - **Workarounds for users:** eject the drive or shut down properly. An ext4 file system with a journal, the default,
    doesn't take this path.

## What to do

1. Update the kernel. If you build your own, apply the commit under References.
2. To see whether your ext4 file system has a journal, run `sudo dumpe2fs -h /dev/<partition>` and look for
   `has_journal`. Ext2 never has one.

## How to check

In a virtual machine with a spare disk image:

1. Write 4 KiB to a file and call `fsync`.
2. Append 4 KiB eight times, wait a moment, and call `fsync` again.
3. Kill the virtual machine at once, without shutting it down.
4. Mount the image and look at the size. It must be 36,864 bytes.

Repeat it, because not every run fails.

## Details

In 4 of 20 simulated power cuts the appended data was lost. The pause before the last `fsync` was between 0 and
190 milliseconds. After the update to 6.12.122, none of the runs lost anything.

## Tested on

- Linux 6.12.0's own file system code, run in an ordinary program (Linux Kernel Library behind FUSE) on an
  x86-64 computer, 22 December 2026. Ending that program by force stood for the power cut.
- An ordinary kernel mount, a real power cut and a physical drive weren't tested.
- Kernel series other than 6.12 and 6.18 weren't checked for the fix.

## References

- Linux: [1308255bbf84](https://git.kernel.org/linus/1308255bbf8452762f89f44f7447ce137ecdbcff), "ext4: fix
  fsync(2) for nojournal mode", and its [6.12
  backport](https://git.kernel.org/stable/c/f8f7f9ed88462dcb2091e4e290a763a0d66b19fd).
- The [report](https://lore.kernel.org/all/87il8nhxdm.fsf@x1.mail-host-address-is-not-set/) that led to the fix.

**Also searched as:** `ext4_fsync_nojournal` · power loss · file size wrong
