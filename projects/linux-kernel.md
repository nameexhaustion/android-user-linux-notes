[Field guide](../README.md) / [Projects](README.md)

# Linux kernel: patches and faults

> **The kernel accepts AI-assisted code, with conditions.** Under its [rules for coding assistants](https://docs.kernel.org/process/coding-assistants.html),
> a human reviews the code, takes full responsibility and adds their own `Signed-off-by`; an AI may not add one. Most of
> these patches were written with AI help, and none carries a sign-off for the kernel.

xp runs the kernel's file system drivers as a library, the [Linux Kernel Library](lkl.md) (LKL), to open USB drives
and disk images. Its patches are made for LKL at commit `d0f76a77e8c2` with the stable patch 6.12.122 applied.

41 patches for faults in the kernel's own code are published here: 38 for ntfs3, two for FAT and one for UDF.
Two of them are backports of upstream commits. Patches that only matter inside LKL
are on [its page](lkl.md), including all those for XFS, btrfs, F2FS, jbd2 and the block layer.

- **[All 41 are in patches/](../patches/README.md#linux-kernel-library)**, listed with LKL's.
- **"Not upstream"** means that the faulty code was still in mainline at `c912c0c963de` (after 7.4), 6.12.123 and
  6.18.70 on 2026-12-22. That comes from reading the source: nothing was run on those kernels, and the mailing lists
  and the ntfs3 maintainer's queue weren't searched.

## ntfs3

[Files on an NTFS drive lose data after writing with `ntfs3`](../linux/file-systems/ntfs3-loses-data-on-ntfs-drives.md)
describes these faults from the user's side, with a table of affected versions.

7.0 moved ordinary file reads and writes to iomap ([099ef9ab9203][iomap]), so most of these patches need porting to
mainline, not just rebasing.

### Ordinary files

| What goes wrong | Where | What the patch changes | State |
|---|---|---|---|
| The record is saved in the middle of a longer write. After a remount, the end of the file reads as zeros | `ni_write_inode`, `frecord.c` | Compares the valid size in the `$DATA` attribute with the one in memory on every save, and stores it if it differs. Before, it was stored only if something else had changed too | Not upstream |
| A file is shortened, synced and appended to within one page. The appended bytes read as zeros after a remount | `ntfs_write_end`, `inode.c` | Raises the valid size to the end of the write, also when the buffer was already mapped | Only for 6.12.y and 6.18.y, which still have the fault. Mainline replaced the code in 7.0, so there is nothing to submit there |
| New data is written, then the file is extended and shortened again in the same page. The new data is lost | `ntfs_get_block_vbo`, `inode.c` | Doesn't read the block from the drive if the folio is already up to date | As above |
| Shortening a file fails for lack of memory or on a read error. The old length returns, but data is gone | `ntfs_truncate`, `file.c` | Loads and holds the cluster runs that will be cut before it drops any cached page | Not upstream. Mainline has moved this code into `ntfs_setattr`, so it needs a rewrite |
| A failed `fallocate` leaves the file too long | `ntfs_fallocate`, `file.c` | Remembers that it raised the size, and trims it back on an error | Not upstream |
| Punching a hole smaller than one allocation unit succeeds, but the old data stays | `ntfs_fallocate`, `file.c` | Zeroes the end of the range too. In a compressed file, it writes the zeros through the compressed write path and never past the end | Not upstream |
| `fsync` can return success before the record is written, if the file is busy | `ni_write_inode`, `frecord.c` | Waits for the lock when the caller asked for a synchronous write. The internal sync that already holds locks still only tries | Not upstream. Found by reading |
| When clearing new space fails, the space stays allocated to nothing | `attr_allocate_clusters`, `attrib.c` | Counts the new fragment before clearing it, so that the undo covers it | Not upstream. Found by reading |
| When memory runs out, the undo frees as many clusters as were requested, not as many as it got. The extra ones may belong to another file | `attr_allocate_clusters`, `attrib.c` | Frees the length of the fragment | Not upstream. Found by reading |

Shortening a file can't be fixed by just calling `attr_set_size` first. Dirty pages would then still map to clusters
that are already free.

Waiting for the lock in `write_inode` may be unwelcome. The patch should also be checked against mainline's
`dcd9d6a47199`, which changed how the parent folder is synced.

### Compressed and sparse files

| What goes wrong | Where | What the patch changes | State |
|---|---|---|---|
| Rewriting a fragmented compressed file gives it clusters that belong to the volume's file table | `run_unpack`, `run.c` | Keeps the marker for a hole as it is when a run is loaded from its middle. The offset was added to the marker too, which made it a real cluster number | Not upstream. Small fix |
| Overwriting a compressed file runs out of space, and parts saved earlier give I/O errors | `attr_allocate_frame`, `attrib.c` and `al_add_le`, `attrlist.c` | Undoes the first step if a later one fails, and holds freed clusters back until no record refers to them | Not upstream |
| An append fails or stops short for lack of space. The file stays too long, and the next append lands after the zeros. Ordinary files are affected too | `ntfs_extend`, `ntfs_file_write_iter`, `file.c` | Trims the size back to what was written | Not upstream. Mainline does this in `ntfs_set_size`, also without an undo |
| A tiny compressed file loses its contents when it first grows | `attr_make_nonresident`, `attrib.c` | Writes the old bytes to the first new cluster, not only to a page that is never written | Similar code in mainline, outcome uncertain |
| After a failed compressed write, reads return data that never reached the drive | `ntfs_compress_write`, `file.c` | Marks the pages of the failed frame as not up to date, and reports the frames already stored as a short write | Not upstream. Incomplete without the undo above |
| A compressed write changes the sizes but doesn't mark the record for writing | `ntfs_compress_write`, `file.c` | Marks the inode dirty at the end | Not upstream. Found by reading |
| On a fragmented volume, a 16-cluster unit is left with 15 clusters. The next write allocates it again and loses the stored data | `attr_data_get_block`, `attrib.c` | One patch finishes the unit without the limit on fragments, or gives it back. A second one fills only the hole when it meets a partly allocated unit | Similar code in mainline, outcome uncertain |
| A write to a file split over several records fails with `EINVAL`. On older kernels it can also overwrite kernel memory | `attr_data_get_block`, `attrib.c` | Looks for the segment that holds the start of the unit, and repacks that one | The crash is fixed in 7.1, 6.12.96 and 6.18.39: [d7ea8495fd30][seg]. By reading, the `EINVAL` is still there |
| After a compressed file is cut and made longer again, old file data can show up instead of zeros | `ni_read_frame`, `frecord.c` | Reads zeros past the valid size when a frame is stored uncompressed, as it already does for a compressed one | Not upstream. In one random run, 3 of 256 files held old data. The fix that zeroes new pages was missing too. By reading, the old data comes from the same file |
| Undoing a failed allocation overwrites the mapping of the next part of the file | `attr_data_get_block`, `attrib.c` | Repacks the runs only up to the old end of the segment it changed | Not upstream |

The undo patch covers three rows (out of space on overwrite, failed append, first growth) and should be split that way
for review. If its undo fails as well, it marks the inode bad. It doesn't cover clusters that an earlier shrink freed
but hasn't recorded yet: they can still be reused too soon.

### Folders and records

| What goes wrong | Where | What the patch changes | State |
|---|---|---|---|
| A large folder grows on a fragmented volume and gets wrong flags. `ntfs-3g` then refuses the volume | `attr_set_size`, `attrib.c` | Saves the attribute's flags before the call that may move the record | Not upstream. Tiny fix |
| Listing a folder that can't be read in full ends early without an error. `rmdir` removes such a folder with the files in it | `ntfs_readdir`, `dir_is_empty`, `dir.c` | Passes the read error on, and leaves the position at the block that failed | Not upstream |
| Names are lost when an index block can't be marked as used after entries were moved into it | `indx_insert_into_root` and the split code, `index.c` | Marks the block first and undoes that if a later step fails | Not upstream |
| After a failed truncate, the sizes in memory and on the disk differ | `ntfs_truncate`, `file.c` | Takes the sizes from the attribute | Not upstream. Before 7.0, 6.12.92 and 6.18.34, the failure was also reported as success: [576248a34b92][trunc] |

`ntfs_rename` also removes the target before it has the new name in place, so a rename over an existing file can lose
that file if the drive fails. xp has no patch for this.

### Faults that 6.12.y added

Kernels up to 6.12.95 don't have these. 6.18.y and mainline have them too, by reading.
[The page above](../linux/file-systems/ntfs3-loses-data-on-ntfs-drives.md#faults-that-newer-kernels-added) says since which version.

| What goes wrong | Where | What the patch changes | State |
|---|---|---|---|
| Reading a compressed file hangs | `ntfs_aops_cmpr`, `inode.c` | Sets `.readahead` again | Not upstream. One line |
| On a drive with clusters below 4 KiB, a compressed write puts old data into other files | `ntfs_read_write_run`, `fsntfs.c` | Marks only the written blocks dirty, not the page | Not upstream |
| A compressed write first reads nearly everything it is about to replace | `ntfs_read_write_run`, `fsntfs.c` | Takes a page without reading it if all of it is replaced | Not upstream |
| `fallocate` on a compressed file shows data from deleted files | `attr_allocate_clusters`, `attrib.c` | Drops the zeroed clusters from the drive's page cache | Not upstream |
| Overwriting a CompactOS file loses the new data | `ni_decompress_file`, `frecord.c` | Writes the decompressed data out and drops it from the drive's page cache | Not upstream |
| The first write to some CompactOS files fails, and they can't be read after it | `ni_read_frame`, `frecord.c` | Stops at the file's last cluster | Not upstream |
| `fsync` marks the drive clean while other files' records are half written | `ntfs_file_fsync`, `file.c` | Leaves the mark to `sync` and unmounting | Not upstream |
| `fdatasync` can return before the new size is stored | `ntfs_file_fsync`, `file.c` | Always waits for the record | Not upstream. Found by reading, not reproduced |

### Older faults, found on 6.12.122

| What goes wrong | Where | What the patch changes | State |
|---|---|---|---|
| New files can't be opened after a power cut if only their folder was synced | `ntfs_create_inode`, `ntfs_link`, `ntfs_rename` | Copies the file's records into the drive's page cache when a name is added | Not upstream |
| On a drive with 4 KiB file records, a very long name empties a folder of about 40 names | `indx_insert_into_root`, `index.c` | Counts the moved entries, splits the block if needed, and restores the root after an error | Not upstream. Needs the patch above for an index block that can't be marked |
| A name is lost after a rename or a deletion | `indx_insert_into_root`, `index.c` | Marks the record as changed | Not upstream. One line |
| A file that was emptied and then marked compressed or sparse can't be written | `ni_new_attr_flags`, `frecord.c` | Clears what follows the normal header, and refuses the change while clusters are reserved | Not upstream |
| Data written where a hole was punched past the end of a file is lost | `ntfs_zero_range`, `file.c` | Stops at the end of the file's last page | 7.0 has a similar limit. For 6.12.y |
| The first write to a small file crashes after its compression was turned off | `ni_new_attr_flags`, `frecord.c` | Sets the file's operations for small files too | Probably gone in 7.0, not tested. For 6.12.y and 6.18.y |

One fault has no known fix: names lost when the power is cut while a folder grows.

### Already upstream

| What goes wrong | Where | What the patch changes | State |
|---|---|---|---|
| A compressed write at or past 4 GiB lands at the start of the file | `ntfs_compress_write`, `file.c` | Casts to 64 bits in two lines | Upstream in 7.2: [a82fbf481513][4g]. **Not in 6.12.123 or 6.18.70** |
| An extended compressed file holds leftover memory or old data | `ntfs_compress_write`, `file.c` | Zeroes the pages that a failed read or write left behind. By reading, only those are left | New pages are zeroed upstream in 7.0, 6.12.75 and 6.18.14: [f223ebffa185][zero]. The rest isn't upstream |

These have no patch here any more, as 6.12.122 has the fixes:

- A write past the valid size of a file crashes the kernel. Only 6.12.0 and 6.12.1 have it. Fixed in 6.13 and 6.12.2: [045fff619312][seg0].
- A damaged or crafted drive can name clusters outside the volume. Fixed in 7.1, 6.12.86 and 6.18.27: [984a415f0195][bounds].
  No crash is known from it.

The 4 GiB fix is worth asking for in stable. The title of its commit is about `SEEK_DATA` and `SEEK_HOLE` and doesn't
mention it, which may be why it wasn't picked up.

**How the ntfs3 patches were tested:** through LKL on image files, first on 6.12.0 on an ARM64 virtual machine. They stopped
every fault that could be reproduced there, except the rename. Later, the whole series was tested on 6.12.122 on x86-64 and ARM64. Failures caused by test code weren't repeated on 6.12.122. Each patch names its version.
An ordinary mount and a real drive weren't tested. The guide page says [how each fault was shown](../linux/file-systems/ntfs3-loses-data-on-ntfs-drives.md#details).

## exFAT and UDF

Only the last has a patch here. 6.12.122 has the fixes for the other three.

| What goes wrong | Where | What the fix changes | State |
|---|---|---|---|
| [Gaps in a file hold old data](../linux/file-systems/exfat-writes-old-data-into-file-gaps.md) after a write past its end | `exfat_extend_valid_size`, `fs/exfat/file.c` | Zeroes new buffers before they are written | [98e2fb26d1a9][exfat], stable since 6.12.10 ([942c6f91ab8d][exfat-stable]) |
| [A small file loses its contents](../linux/file-systems/udf-inline-file.md) when it grows out of its inode | `udf_expand_file_adinicb`, `fs/udf/inode.c` | Keeps the data that was stored in the inode when it moves to a block of its own | [62333e480d12][udf] after [97e9d759a419][udf-move], in 7.3 and 6.12.112 |
| An unaligned `O_DIRECT` write past the valid size fails, but has already filled the file with zeros up to there | `exfat_file_write_iter`, `fs/exfat/file.c` | Checks the alignment first | [2e94e5bb94a3][exfat-dio], and in 6.12.y ([ad6e5bdca39b][exfat-dio-stable]) |
| [Data written after a file was made longer](../linux/file-systems/udf-loses-data-written-after-growing-file.md) is wrong or zero | `udf_extend_file`, `fs/udf/inode.c` | Finds the last real extent before an empty indirect one, and rounds that up | Not upstream |

**Tested** through LKL on 6.12.0, with the first three fixes as backports. A random exFAT test failed with 10 of 10 seeds before the backport and with 0 of 200
after it. For UDF, a fixed test that leaves a gap failed before and passed after.

## FAT

| What goes wrong | Where | What the patch changes | State |
|---|---|---|---|
| [Copying many small files is very slow](../linux/file-systems/copying-many-files-to-usb-stick-slow-vfat-flush.md) with the `flush` mount option: every close of a written file sleeps for 0.1 s | `fat_file_release`, `fs/fat/file.c` | Still starts the writes, but doesn't sleep | **Not for upstream.** A [report](https://bugzilla.kernel.org/show_bug.cgi?id=198605) of slow copies with `flush` was closed as intended. Kept in xp only |
| With `flush`, a close and the background writer can work on the same file at once and split its writes into smaller requests | `fat_flush_inodes`, `fs/fat/inode.c` | Lets only one of them write a file at a time | Backport of [4e5e1c6a26a7][fatsync] |

The sleep is deliberate. The first patch changes what `flush` means and is unlikely to be accepted as it is. It is listed for the cost: 2,000
files took 441 s with the sleep and 3.5 s without it. xp's setup closes each file twice, which doubles the wait.

## XFS, btrfs, F2FS, jbd2 and the block layer

xp's patches here deal with LKL's small, fixed memory without an MMU, or with timers that keep an idle LKL awake. No
fault of an ordinary kernel is claimed. They are listed under
[Small memory](lkl.md#file-systems-in-a-small-memory-pool) and [Core and library](lkl.md#core-and-library).

[fatsync]: https://git.kernel.org/linus/4e5e1c6a26a7514d2a895e9b4d766040c1b79f55
[iomap]: https://git.kernel.org/linus/099ef9ab9203dff327f2d61e44773f9acbc01f13
[trunc]: https://git.kernel.org/linus/576248a34b927e93b2fd3fff7df735ba73ad7d01
[4g]: https://git.kernel.org/linus/a82fbf481513a9546c06c4120571f75555c04581
[zero]: https://git.kernel.org/linus/f223ebffa185cc8da934333c5a31ff2d4f992dc9
[seg]: https://git.kernel.org/linus/d7ea8495fd30
[seg0]: https://git.kernel.org/linus/045fff619312
[bounds]: https://git.kernel.org/linus/984a415f0195
[exfat-dio]: https://git.kernel.org/linus/2e94e5bb94a3e641a25716a560bf474225fda83c
[exfat-dio-stable]: https://git.kernel.org/stable/c/ad6e5bdca39bc350f78b20fb3b868b826dfb096a
[exfat]: https://git.kernel.org/linus/98e2fb26d1a9eafe79f46d15d54e68e014d81d8c
[exfat-stable]: https://git.kernel.org/stable/c/942c6f91ab8d82a41650e717940b4e577173762f
[udf-move]: https://git.kernel.org/linus/97e9d759a4193eabe4d8b6ecac093aac664c16e3
[udf]: https://git.kernel.org/linus/62333e480d12ab186f89fe2725b372d12f72d5eb
