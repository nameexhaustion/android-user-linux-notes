[Field guide](../README.md) / [Projects](README.md)

# Linux Kernel Library: patches and faults

> **LKL's repository states no rule of its own on AI-written code** in its README, and has no contribution guide at its top. It is
> a fork of the kernel, whose [rules for coding assistants](https://docs.kernel.org/process/coding-assistants.html) ask for human review and a human's
> `Signed-off-by`. Most of these patches were written with AI help, so ask LKL's maintainers before submitting one.

xp opens USB drives and disk images with `lklfuse`, the FUSE server that comes with the
[Linux Kernel Library](https://github.com/lkl/linux) (LKL). Each mount gets its own process with 32 MiB of memory for
the kernel. The patches are made for commit `d0f76a77e8c2`, which is Linux 6.12.0.

This page describes 37 patches: 34 of use to others, some only in part, and 3 only for xp. Two of
the 34 change code that LKL has since replaced, so they aren't for upstream. One is a backport. Patches for
faults in the kernel's own code are on the [Linux kernel](linux-kernel.md) page.

- **[The patches are in patches/](../patches/README.md#linux-kernel-library):** 39 files for this page, as two of the patches were split. The
  same list holds the 31 for the kernel's own faults.
- **libfuse 3.17 or newer** is needed to build `lklfuse` with the whole series: the patch for the
  [caller's rights](#only-for-xp) calls `fuse_set_feature_flag`. Ubuntu 24.04 has 3.14.
- **Two btrfs fixes are missing.** The series applies to Linux 6.12.0 and doesn't include them, so a build from it still has
  these faults. Apply these commits from the stable kernel too (not tried on top of the series):
  - [A drive no longer mounts after a power cut](../linux/file-systems/btrfs-does-not-mount-after-power-cut-moved-folder.md):
    [d478f50727c3](https://git.kernel.org/stable/c/d478f50727c3ee46d0359f0d2ae114f70191816e).
  - [An emptied file has its old size again](../linux/file-systems/btrfs-truncated-file-returns-to-old-size-after-power-cut.md):
    [91990732ec4c](https://git.kernel.org/stable/c/91990732ec4ce5c09361d498c6d621f5a76ee1f2).
- **What was compared:** LKL's `HEAD` on 2026-12-22, `276e63de2375`, based on Linux 6.18. Nothing was built or run on it, and open
  issues and pull requests weren't searched. "Not upstream" means that the file still has the faulty code there. "Not
  compared" means that mainline has no such change, but LKL's own copy of the file wasn't checked.

## lklfuse

All in `tools/lkl/lklfuse.c`, which has hardly changed since the pinned commit.

| What goes wrong | Where | What the patch changes | State |
|---|---|---|---|
| A write that stored part of its data before the disk filled up reports only an error | `lklfuse_write` | Returns the number of bytes stored | Not upstream. Small and ready for review |
| Listing an open folder a second time gives nothing | The readdir handler | Rewinds the inner folder when FUSE asks for offset 0 | Not upstream. Small and ready for review |
| `O_EXCL` isn't passed on when a file is created | `lklfuse_open3` | Adds the flag | Not upstream. No failure shown through an ordinary FUSE mount |
| If the inner file system can't be opened, a dead mount is left behind | Startup | Starts LKL and reads the root folder before the FUSE mount appears | Not upstream. Needs `-f`, because LKL's threads don't survive the fork into the background |
| SIGTERM while a file is open can end the server before the inner file system is synced | Teardown | Unmounts FUSE first, closes the remaining files, then unmounts the inner file system. If that fails, it syncs it | Not upstream |
| [`.fuse_hidden` files stay behind](../linux/file-systems/fuse-hidden-files-stay-after-deleting-open-file.md) after an open file is deleted | The release and unlink handlers | Lets the clean-up on last close remove the file with the server's own rights | Not upstream. Mostly needed with the caller's rights applied, see [Only for xp](#only-for-xp) |
| [An NTFS drive with a hibernated Windows on it is mounted for writing](../linux/file-systems/ntfs3-writes-to-hibernated-windows-drive.md) | Mount | Mounts read-only first and looks at the start of `hiberfil.sys`. Remounts for writing only if that is safe, and shows a read-only result on the FUSE mount too | Not upstream. Falling back to read-only instead of failing is a matter of policy |
| Reading or writing a file opened with `O_DIRECT` fails with `EFAULT` or `EINVAL` | `lklfuse_open3`, `lklfuse_read`, `lklfuse_write` | Copies the data through pages mapped inside LKL, 1 MiB at most, and follows changes made with `fcntl`. NTFS files stay buffered, because direct I/O on `ntfs3` read back wrong data in a random test | Not upstream. Needs the two changes for direct I/O [below](#core-and-library) |
| The server uses more memory than it needs | Startup | Limits glibc to one malloc arena, and lowers LKL's default memory from 64 to 32 MiB | Not upstream. The arena limit is of general use. The lower default is xp's choice |
| A mount fails because 32 MiB are too few, for example to replay a log | Mount | Runs itself again once with 128 MiB. LKL can't start twice in one process | Not upstream. Mostly policy |

**Tested:**

- Short write, on a full 32 MiB ext4 image: the file grew by 65,536 bytes while the original reported `ENOSPC`. The
  patched server returned 65,536.
- Second listing: 3 entries, then 0 with the original. 3 and 3 with the patch.
- `O_EXCL`: 8 processes raced to create one file, 32 times. The original passed too, probably because the FUSE client in the
  kernel already keeps them apart.
- Mount check: one good mount, and one start without `-f`, which is refused.
- One malloc arena lowered resident memory from 85 to 29 MiB. With 32 instead of 16 MiB for the kernel, writing 512 MiB took
  0.77 s instead of 1.46 s.

## Core and library

| What goes wrong | Where | What the patch changes | State |
|---|---|---|---|
| `fsync` inside LKL never reaches the backing file or drive | `tools/lkl/lib/virtio_blk.c` | Offers the virtio flush feature, handles the flush request and returns the result of the host's sync | Not upstream |
| A read-only XFS mount on a read-only disk fails with an I/O error, because XFS tries to write its log | `virtio_blk.c`, `struct lkl_disk` in `lkl.h` | Adds a read-only field and offers the virtio read-only feature. Callers must set the new field to zero otherwise | Not upstream |
| An idle mount wakes the host 100 times a second | `arch/lkl/kernel/cpu.c`, `syscalls.c` | After the last host call, gives the CPU back to the kernel's idle task. That parks until an interrupt or a caller arrives | Not upstream |
| With that change, each host call has to wake the idle task on another core, about 30 µs | `cpu.c`, `syscalls.c`, `kernel/sched/features.h` | Leaves the host task current when nobody waits for the CPU, and parks at the next tick. A call then costs about 2 µs | Not upstream. The patch also turns the scheduler's `DELAY_DEQUEUE` off for every build, which should be limited to LKL |
| Each direct I/O transfer lowers the reference count of its pages by 1,023 too many, so a page in use can be freed | `mm/gup.c` and `is_zero_pfn`, `pgtable.h`, without an MMU | Counts a pin as a pin, and leaves the shared zero page alone | Upstream: [da01399b90a7][pin] in 7.4, 6.12.120 and 6.18.65, and [652d12bc74a0][zeropfn] in 7.1 |
| An `O_DIRECT` read across the end of a btrfs file panics LKL | `fault_in_safe_writeable`, `mm/gup.c`, without an MMU | Returns early, as all pages are in memory | Not in Linux 7.4 |
| The block layer's timeout timer still wakes an idle LKL after all I/O has ended | `block/blk-mq*.c` | With one CPU and one unshared queue, stops the timer when the last request finishes. Checks again before starting it anew | Not compared |

## File systems in a small memory pool

LKL has a fixed pool of memory here, no MMU and no compaction, so larger blocks run out early. Its OOM killer has
nothing to kill and panics. Most limits below are a share of the pool. The shares were chosen for 32 MiB and need
measuring for other sizes.

| What goes wrong | Where | What the patch changes | State |
|---|---|---|---|
| Work with much metadata, such as `chown` on thousands of files, gets stuck reclaiming memory | `mm/page-writeback.c`, `mm/page_alloc.c` | Writes dirty data back every 0.1 s and turns off the watermark boost | Not compared |
| 16 to 32 KiB extended attributes panic LKL | `fs/xattr.c`, and code in ext4, btrfs, ntfs3 and XFS | Lets these allocations fail, and sizes the buffer by the value where it can | Not compared |
| **ext4:** a volume with a large journal panics or loops | `jbd2_journal_get_max_txn_bufs` | Limits a transaction to 1/8 of memory. The limit belongs in this function, because the credits for overhead are derived from it. Limiting it elsewhere gives false `ENOSPC` | Not compared |
| **F2FS:** a 200 GB volume doesn't mount | The segment and node tables in `fs/f2fs`, `arch/lkl/mm/bootmem.c` | Takes these tables from host memory, up to 512 MiB per process. They need about 115 MiB per TiB | Not compared |
| **F2FS:** creating files stalls for minutes | `excess_dirty_threshold`, `fs/f2fs/segment.c` | Limits it to 1/32 of memory | Not compared |
| **XFS:** log items or pinned inodes fill the whole pool | `XLOG_CIL_SPACE_LIMIT`, `xfs_icache.c` | Two patches: limits the log items to 1/16 of memory, and forces the log out when reclaim meets a pinned inode | Not compared |
| **XFS:** buffers of 2 to 16 pages can't be allocated once memory is fragmented | `xfs_buf.c` | Keeps a small reserve of such blocks while mounted, and waits for one to come back | **Not for upstream.** LKL has since replaced this code. Check first whether the fault still exists there |
| **XFS:** allocations that may fail call the OOM killer | `xfs_log*.c`, `lib/rhashtable.c` | Asks for memory without the OOM killer, and waits before trying again | Not compared |
| **XFS:** recovering a large log panics or hangs | `xfs_log_recover.c`, `xfs_buf.c` | Counts the memory recovery needs. Fails the mount above half of the pool, or after 5 s without a freed buffer | **Not for upstream** as it is: it builds on the reserve above |
| **btrfs:** log replay without enough memory never ends | `mm/page_alloc.c`, `tree-log.c`, a new optional host call | Ends the process with "Out of memory" after 5 s without progress. The disk is as after a power cut | Not compared. Ending the process suits `lklfuse`, not every user of LKL |
| **btrfs:** work in many folders hangs | `BTRFS_DIRTY_METADATA_THRESH`, `fs/btrfs/fs.h` | Lowers the fixed 32 MiB to 1/8 of memory if that is less | Not compared |

With the F2FS tables on the host, a 4 TiB volume mounted. An 8 TiB one fails with `ENOMEM`, because it goes over the
limit of 512 MiB.

**EROFS:** LKL [panics when it mounts any image](../linux/file-systems/lkl-erofs-mount-panics-compression.md) if EROFS compression is built in. xp has no patch
for that and turns `CONFIG_EROFS_FS_ZIP` off.

## ntfs3 inside LKL

| What goes wrong | Where | What the patch changes | State |
|---|---|---|---|
| Opening a compressed file crashes: `vmap` is a `BUG()` without an MMU | `ni_read_frame`, `ni_write_frame` in `fs/ntfs3/frecord.c` | Copies each frame through contiguous 64 KiB buffers, kept until unmount and guarded by one lock per mount. A second patch copies only the pages that hold data | Mainline still calls `vmap` here, so other builds without an MMU should be affected too |
| Compressing needs one 128 KiB block, which a fragmented pool can't give | The compression context and frame buffers | Takes them from host memory | Not compared. Needs the F2FS host allocator |
| Very large folders list only in part, or LKL panics | Run arrays and bitmap tables | Takes those larger than a page from host memory. A second patch silences the kernel's warning about large run arrays | As above |
| Heavily fragmented files fail with `ENOMEM` | Attribute lists | Takes lists larger than a page from host memory | As above |

**Tested** with the 32 MiB pool: before, a folder with 80,000 names listed 44,778 of them or panicked. A file failed at 183,492
fragments. With the patches, 300,000 fragments worked.

## Only for xp

- **`fsync` on the root folder syncs the whole volume.** xp's FUSE client uses it in place of `syncfs`.
- **Requests run with the caller's rights.** Stock `lklfuse` runs them all as LKL's root. xp's FUSE client passes the
  caller's identity along in a private way. The idea of applying the caller's user, groups and capabilities inside LKL
  could be reused, but not this patch.
- **File identity through a private extended attribute.** xp's client uses it to recognise the same file again.

[pin]: https://git.kernel.org/linus/da01399b90a7
[zeropfn]: https://git.kernel.org/linus/652d12bc74a0
