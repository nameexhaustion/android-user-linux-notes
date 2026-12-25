---
component: Linux ntfs3 driver
status: reproduced
---

# Files on an NTFS drive lose data after writing with Linux's `ntfs3`

Linux `ntfs3` driver · seen on 6.12.0 and 6.12.122 · most faults are still in the code of 6.12.123, 6.18.70 and 7.4

- **Symptom:** a file written to an NTFS drive looks right until the drive is mounted again. Then part of it
  reads as zeros, holds other data or gives an I/O error. The write itself often reported no error.
- **Cause:** several separate mistakes in how `ntfs3` records a file's size and location. Compressed files,
  sparse files and nearly full drives run into most of them, but ordinary files are affected too. Updates from 2026
  [added new ones](#faults-that-newer-kernels-added).
- **Fix:** partial. Newer kernels have [some of the fixes](#which-kernels-have-which-fix), but no kernel checked has
  them all.
  - **Workarounds for users:** mount NTFS drives read-only with `ntfs3`, and write to them with another driver or from Windows.

**How sure this is:** the faults were reproduced on Linux 6.12.0, and the newer ones on 6.12.122, with the driver running
as a library instead of an ordinary mount. For the other kernels only the source was read, from 2026-12-22 to 2026-12-25.

## What to do

**In the kernel,** the [tables below](#which-kernels-have-which-fix) list what is fixed and what is still open, and
[Details](#details) names the function behind each fault.

The rest of this section is for users.

**Find out which driver you use.** `findmnt -no FSTYPE <mount point>` prints `ntfs3` for this driver. The
older `ntfs-3g` shows as `fuseblk`.

**To read a drive,** mount it read-only (replace `sdX1` with its partition):

```sh
sudo mount -t ntfs3 -o ro /dev/sdX1 /mnt
```

**To write to it,** use Windows or `ntfs-3g`, a separate driver. `ntfs-3g` wasn't put through the same tests.

```sh
sudo mount -t ntfs-3g /dev/sdX1 /mnt
```

If you must write with `ntfs3`:

- Keep another copy of everything on the drive.
- Leave plenty of free space, and don't write to compressed files or folders. That includes a Windows system drive
  compressed with CompactOS.
- After a power cut or an unplugged drive, run `chkdsk` in Windows even if nothing asks for it. Newer kernels can
  [mark a damaged drive as clean](#faults-that-newer-kernels-added).
- After copying, unmount, mount again and compare with the source, for example with `diff -r`. A comparison
  before the remount can read correct data from memory and miss the loss.

**If a drive is already damaged,** stop writing to it. Mount it read-only and copy off what you need, and make
an image of the partition if you can. Only then run `chkdsk` in Windows: it can repair the volume's structure,
but it can't bring back lost contents and may discard more.

## Which kernels have which fix

"Present" means the faulty code is still there. For 7.4 and mainline it doesn't prove that the
fault still happens, because 7.0 rewrote how ordinary files are read and written.

### Ordinary files

| What triggers it | What you get | 6.12.123 and 6.18.70 | 7.4 and mainline |
|---|---|---|---|
| Linux saves the file's record in the middle of a longer write | The end of the file reads as zeros after a remount | Present | Present |
| A file from an earlier mount is shortened within its last 4 KiB block, then appended to past its old size | The bytes from the old size to the end of that block read as zeros, at the latest after a remount | Present | Code replaced in 7.0 by [099ef9ab9203][iomap], not tested |
| New data is written, then the file is extended and shortened again at once | The new data reads as zeros after a remount | Present | Code replaced in 7.0, not tested |
| An append or `fallocate` runs out of space | The file stays too long and ends in zeros. The next append lands after them | Present | Present |
| Shortening a file fails on a read error or lack of memory | The old length returns, but data is gone | Present | Present |
| The same failure, as the program sees it | It is told that the file was shortened | Fixed in 6.12.92 and 6.18.34 by [576248a34b92][trunc] | Fixed in 7.0 |

### Compressed and sparse files

Windows makes a file compressed when "Compress contents to save disk space" is set on it or its folder.

| What triggers it | What you get | 6.12.123 and 6.18.70 | 7.4 and mainline |
|---|---|---|---|
| A fragmented compressed file is rewritten | The file and the volume's file table claim the same space. Files read wrong, and the volume may no longer mount | Present | Present |
| A compressed file is written at or past 4 GiB | The data overwrites the start of the file | **Not fixed** | Fixed in 7.2 by [a82fbf481513][4g] |
| Overwriting a compressed file runs out of space | Other, already saved parts give I/O errors after a remount | Present | Present |
| The same failed write, before a remount | Reads return data that never reached the drive | Present | Present |
| A very small compressed file grows for the first time | Its old contents are lost, even if the write succeeds | Present | Similar code, outcome uncertain |
| A compressed file is extended | The new part holds leftover memory instead of zeros | Fixed in 6.12.75 and 6.18.14 by [f223ebffa185][zero] | Fixed in 7.0 |
| A sparse file with 16-cluster units, as Windows makes them, is written on a fragmented drive | Saved data reads as zeros after a remount | Present | Similar code, outcome uncertain |
| A compressed file is cut and made longer again | The new part can show old data, by reading from the same file, instead of zeros | Present | Present |
| A hole smaller than one unit is punched | The call succeeds, but the old data stays | Present | Present |
| A hole is punched past the end of a sparse file, and the file is written there later | The later data reads as zeros after a remount, even if it was synced | Present | Code replaced in 7.0, which stops the hole at the end of the file. Not tested |
| A file is emptied, then marked compressed or sparse | Writing to it gives I/O errors. After a remount it can't be read either | Present | Present |

### Faults that newer kernels added

These weren't in 6.12.0. They are in the code of 6.12.123, 6.18.70 and 7.4, and were reproduced on 6.12.122.

| What triggers it | What you get | First version with it |
|---|---|---|
| A file that Windows compressed with CompactOS is overwritten | The old data comes back at the next sync, even after `fsync` succeeded | 6.12.119, 6.18.65 and 6.19 |
| The first write to such a file, if it uses 8, 16 or 32 KiB blocks and doesn't end on a full one | The write fails with "No such file or directory", then reading the file gives I/O errors | The same |
| A compressed file is written on a drive with clusters below 4 KiB | **Other files** next to it get old data back | The same |
| `fallocate` reserves space in a compressed file | The new part shows data from deleted files instead of zeros. A later small write saves that data in the file | The same |
| A compressed file is read | The program can hang for ever. Seen with the driver running as a library, not checked on an ordinary mount | The same |
| A compressed file is written | Slow: the driver first reads nearly everything it is about to replace | The same |
| `fsync` on any file, then a power cut or an unplugged drive | The drive is marked clean although other files' records are half written. Nothing asks for a check | 6.12.96, 6.18.39 and 7.0 |

Windows formats drives of ordinary size with 4 KiB clusters. `ntfsinfo -m /dev/sdX1` shows the size of yours, and the size of
its file records (MFT records). They were 4 KiB on test images with 4,096-byte sectors, and 1 KiB with 512-byte ones.

### Crashes

| What triggers it | 6.12.y and 6.18.y | Newer kernels |
|---|---|---|
| A write past the part of a file that holds data | Only in 6.12.0 and 6.12.1: fixed by [045fff619312][seg0] | Fixed in 6.13 |
| A write to a compressed or sparse file whose list of clusters is split over several records | Fixed by [d7ea8495fd30][seg], in 6.12.96 and 6.18.39 | Fixed in 7.1 |
| The first write to a small file after its compressed attribute was turned off | Present in 6.12.0, 6.12.123 and 6.18.70 | Probably gone in 7.0, which replaced the write path. Not tested |

### Folders and failing drives

| What triggers it | What you get | 6.12.123 and 6.18.70 | 7.4 and mainline |
|---|---|---|---|
| A folder with thousands of files grows on a fragmented drive | Wrong flags in its record. `ntfs-3g` then refuses the volume | Present | Present |
| `rmdir` on a folder that can't be read | The folder is removed with the files in it | Present | Present |
| Listing a folder that can't be read in full | The list ends early without an error | Present | Present |
| Renaming over an existing file while the drive fails | The existing file is lost. The renamed one survives | Present | Present |
| New files are made in a folder, only the folder is synced, then the power is cut | The names are listed, but the files can't be opened ("Invalid argument"). The same goes for new links and new names | Present | Present |
| On a drive with 4 KiB file records, a file with a very long name is added to a folder of about 40 | Every name in the folder is lost | Present | Present |
| The power is cut while a growing folder is reorganized, from about 37 short names on | Up to half of its names are lost | Seen on 6.12.122. Others not checked | Not checked |
| Renaming over an existing file, or deleting one, in a folder with many files | The next name in the folder can be lost, and the old name points to a deleted file | Present | Present |

## Details

For maintainers, the functions involved and how each fault was shown on 6.12.0, unless it says otherwise:

| Fault | Where | How it was shown |
|---|---|---|
| Record saved during a write | `ni_write_inode` stores the initialized size only if something else changed too | 9 of 10 runs lost data with 32 MiB of memory for the kernel. 0 of 30 did after the fix |
| Shortened, then appended | `ntfs_write_end` doesn't raise the initialized size when the buffer is already mapped | A fixed test. Rerun on x86-64: 5,000 bytes cut to 4,500, then appended to up to 5,500 or 9,000. 40 of 40 files from an earlier mount lost data, 0 of 80 made in the same mount. `fsync` in between made no difference |
| Extended, then shortened | `ntfs_get_block_vbo` reads the old block over newer data in memory | A fixed test |
| Out of space on append | The size is raised before the data is written, and not set back | 4 of 4 runs on compressed files, and a fixed test on ordinary ones |
| Failed `fallocate` | `ntfs_fallocate` doesn't set the size back | A fixed test |
| Failed shortening | Cached data is dropped before `attr_set_size`, which can fail | A forced memory failure |
| Space shared with the file table | `run_unpack` adds an offset to the marker for a hole, which turns the hole into real clusters | One 300-frame file rewritten 1,500 times on a 64 MiB volume, in 2 s. `ntfscluster` confirmed the two owners |
| 4 GiB | A 32-bit mask in `ntfs_compress_write` | A fixed test |
| Out of space on overwrite | `attr_allocate_frame` can't undo its change | 2 of 5 random runs on a full, fragmented volume |
| Failed write read back | `ntfs_compress_write` marks the pages valid even after an error | A fixed test |
| First growth of a small file | `attr_make_nonresident` puts the old bytes only in a page that is never written | A fixed test |
| Leftover memory | `ntfs_compress_write` didn't clear new pages | Random runs |
| 16-cluster units | `attr_data_get_block` takes a partly allocated unit for an empty one, or undoes a failed allocation over the next part of the file | Fixed and random tests. The images were edited to have such units, not made by Windows |
| Small hole | `ntfs_fallocate` skips the end of the range | A fixed test |
| Wrong flags | `attr_set_size` reads the flags after the record may have moved | A fixed test |
| `rmdir` and listing | `dir_is_empty` ignores read errors, and `ntfs_readdir` jumps to the end | An image cut short to cause read errors. The listing gave 5 of 20 names, and `rmdir` removed all 20 files |
| Rename | `ntfs_rename` removes the target first | A forced I/O error |
| Lost name after a rename | `mi_resize_attr` returns without marking the record if the size stays the same, and `indx_insert_into_root` relies on it | 1 of 30 runs on 6.12.0, and most runs on 6.12.122, whose `fsync` also writes the parent folder |
| Hole past the end | `ntfs_zero_range` makes buffers dirty in pages wholly past the end of the file. Writeback skips those pages, so a later write finds its buffer already dirty and is never stored | A fixed test on 6.12.122: write 3,000 bytes at 500, punch 20,000 at 5,000, `fsync`, write 100 at 8,192, remount. The last write reads as zeros, in `ntfs-3g` too. It happens with clusters of 8 to 64 KiB, and with 4 KiB clusters if the file has 16-cluster units, as Windows makes them |
| Emptied, then marked | `ni_new_attr_flags` enlarges the attribute's header and leaves old bytes in the new field for the total size, so the record is rejected | A fixed test on 6.12.122 |
| Hang on reading | [f35590ee26f5][cache] removed `readahead` from `ntfs_aops_cmpr`. The kernel then holds all pages of the window locked and hands them over one by one, and `ni_read_folio_cmpr` waits for the others | Reads hung on 6.12.122, run as a library |
| Slow compressed writes | `ntfs_read_write_run` reads each page before it replaces all of it | 6.12.122: copying 96 MiB into a compressed folder read 79 MiB in 20,000 requests, and 1.3 MiB with the fix |
| Folder synced alone | The name reaches the drive with the folder. The file's own record stays in memory until the file is written out | 6.12.122: 146 of 146 names broken after the driver was killed, 0 with the fix |
| Long name in a small folder | `indx_insert_into_root` reads how full the new block is before it copies the old names there. The new name then doesn't fit, after the old place was emptied | 6.12.122: folders of 20 to 60 short names, then one of up to 250 characters. Not with 1 KiB records |
| Power cut in a growing folder | Not confirmed. Probably `indx_insert_into_buffer`, if the shortened block is stored before the new one | 6.12.122, simulated power cuts |
| CompactOS file overwritten | `ni_decompress_file` leaves the old data dirty in the drive's page cache. The file is then written past that cache | 6.12.122: all 16 blocks lost in 2 of 2 files. None on 6.12.0 |
| CompactOS file's first write | `ni_read_frame` copies a whole block, past the file's last cluster | 6.12.122: fixed tests with 8, 16 and 32 KiB blocks |
| Clusters below 4 KiB | `ntfs_read_write_run` marks a whole page dirty, with the neighbouring clusters in it | 6.12.122, 512-byte clusters: 168 of 400 files wrong after a remount |
| Deleted data after `fallocate` | `attr_allocate_clusters` zeroes the clusters on the drive, but old copies stay in the drive's page cache, through which compressed files are read | 6.12.122: 240 of 240 blocks wrong after a remount. None on 6.12.0 |
| Crash after turning compression off | `ni_new_attr_flags` changes `a_ops` only for nonresident files. A small file keeps `ntfs_aops_cmpr`, which has no `write_begin` | A fixed test, on 6.12.0 and 6.12.122 |
| Drive marked clean | `ntfs_file_fsync` calls `ntfs_set_state(sbi, NTFS_DIRTY_CLEAR)` | 6.12.122: 18 of 22 simulated power cuts left a damaged drive that mounted without a warning. 0 of 18 on 6.12.0 |
| Old data after cutting and extending | `ni_read_frame` doesn't zero a frame that is stored uncompressed | One random run: 3 of 256 files |
| Crash past the written part | `ntfs_extend_initialized_size` passes an end where a length is expected | The kernel panicked before the fix, not after |
| Crash with a list split over records | `attr_data_get_block` combines one part's record with another part's attribute | Images edited to have such a list |

Four more were found only by reading 6.12.0, never reproduced. The code is unchanged in 6.12.123, 6.18.70, 7.4
and mainline:

- `fsync` can return success before the file's record is written, if the file is busy at that moment
  (`ni_write_inode`).
- `ntfs_compress_write` doesn't mark the file's record for writing after changing its sizes.
- When memory runs out, `attr_allocate_clusters` frees as many clusters as were requested, not as many as it got.
  The extra ones may belong to another file.
- When clearing new space fails, `attr_allocate_clusters` leaves that space marked as used.

One more was found by reading 6.12.122, and is in all the later kernels checked. `ntfs_file_fsync` doesn't wait for the
file's record on `fdatasync`, so appended data can be lost in a power cut. 50 test rounds didn't show it.

**Fixes that worked** on 6.12.122:

- **CompactOS:** in `ni_decompress_file`, write the decompressed clusters out, wait, and drop them from the drive's page
  cache before the file becomes an ordinary one. In `ni_read_frame`, stop at the last cluster (only this fault was
  tested with that change, not the whole set).
- **Small clusters:** mark only the blocks that were written as dirty, not the page.
- **`fallocate`:** after the zeroing in `attr_allocate_clusters`, drop those clusters from the drive's page cache with
  `truncate_inode_pages_range`.
- **Crash after turning compression off:** set `a_ops` in `ni_new_attr_flags` for resident files too.
- **Clean mark:** don't clear the flag in `fsync`. `sync` and unmounting still do.
- **Hole past the end:** in `ntfs_zero_range`, stop at the end of the page that holds the end of the file. Synced data was lost in
  32 of 104 runs before, and in 0 of 320 after.
- **Emptied, then marked:** in `ni_new_attr_flags`, clear everything after the normal header, and refuse the change while clusters
  are reserved.
- **Hang on reading:** set `.readahead` in `ntfs_aops_cmpr` again.
- **Slow compressed writes:** when a whole page is replaced, take it without reading it, and mark it valid only once it is filled.
- **Folder synced alone:** when a name is added, copy the file's records into the drive's page cache. Creating 5,000 files took at
  most 0.5 % longer.
- **Long name in a small folder:** read the used size again after the copy, and split the block if the name doesn't fit.
- **Lost name:** set `mi->dirty` in `indx_insert_into_root` after the entry goes in.

The CompactOS, small-cluster and `fallocate` faults came with [f35590ee26f5][cache].

Running `ntfs3` through LKL also has limits of its own, in memory and with compressed files. They don't apply to
an ordinary kernel and aren't listed.

## Tested on

- Linux 6.12.0's `ntfs3`, run as a library (LKL) behind a FUSE server on an ARM64 virtual machine, on image files
  of 16 to 64 MiB made with `mkntfs`. An ordinary kernel mount, a physical drive and Windows weren't tested.
- The kernel had 32 MiB of memory by default and wrote changes back every 0.1 s, not every 5 s as Linux normally
  does. Both make the first fault more likely than on an ordinary system.
- Linux 6.12.122's `ntfs3`, run the same way on x86-64 and ARM64 virtual machines, on 23 to 25 December 2026. Power cuts
  were simulated, for example by killing the driver. The shortened file was rerun on 6.12.0 on x86-64 on 25 December 2026.
  The CompactOS files were made with `ntfs-3g`, and the files with 16-cluster units by editing the image, not by Windows.
- xp's [patches](../../patches/README.md#linux-kernel-library), in their form for 6.12.0, stopped the faults reproduced there, except the two with
  renames, the hole past the end, the crash after turning compression off, and those with folders and emptied files that were
  found on 6.12.122. They are now made for 6.12.122. There they also stop the
  faults that newer kernels added and the ones named here, but not the names lost in a power cut while a folder grows, nor the
  file lost by a rename on a failing drive.
  The tables above say which faults Linux itself has fixed.
- Source read for later kernels: 6.12.123, 6.18.70, 7.4 and mainline at `c912c0c963de`, all on 2026-12-22. For the faults
  added since 6.12.0, the lost name and the crash after turning compression off: 6.12.123, 6.18.70 and 7.4 on 2026-12-24. For the
  hole past the end, the emptied file, the hang, the slow writes, the folder synced alone and the long name: the same
  three and 7.0 on 2026-12-25. Fix versions come from comparing the driver's source between releases. The developers' queue and mailing lists weren't
  searched for pending fixes.

## References

- [576248a34b92][trunc], "fs/ntfs3: handle attr_set_size() errors when truncating files", by Konstantin Komarov
- [a82fbf481513][4g], by Konstantin Komarov. Its title, "fs/ntfs3: reject SEEK_DATA and SEEK_HOLE past EOF early",
  doesn't mention the 4 GiB fix. For an older kernel, the two lines that add `(u64)` in `ntfs_compress_write` are
  the ones to take.
- [f223ebffa185][zero], "fs/ntfs3: Initialize new folios before use", by Bartlomiej Kubik
- [099ef9ab9203][iomap], "fs/ntfs3: implement iomap-based file operations", by Konstantin Komarov
- [f35590ee26f5][cache], "fs/ntfs3: remove ntfs_bio_pages and use page cache for compressed I/O", by Konstantin Komarov

[seg]: https://git.kernel.org/linus/d7ea8495fd30
[seg0]: https://git.kernel.org/linus/045fff619312
[trunc]: https://git.kernel.org/linus/576248a34b927e93b2fd3fff7df735ba73ad7d01
[4g]: https://git.kernel.org/linus/a82fbf481513a9546c06c4120571f75555c04581
[zero]: https://git.kernel.org/linus/f223ebffa185cc8da934333c5a31ff2d4f992dc9
[cache]: https://git.kernel.org/linus/f35590ee26f5722bfe12cdff14396c4c057a8f74
[iomap]: https://git.kernel.org/linus/099ef9ab9203dff327f2d61e44773f9acbc01f13

**Patches from xp:** [37 in Linux Kernel Library](<../../patches/README.md#linux-kernel-library>)

**Also searched as:** NTFS corruption · data loss · zeros after remount · WofCompressedData · 64 KiB clusters · `FALLOC_FL_PUNCH_HOLE` · punch hole · fsync directory · read hangs
