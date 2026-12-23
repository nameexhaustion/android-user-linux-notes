---
component: Linux ntfs3 driver
status: reproduced
---

# Files on an NTFS drive lose data after writing with Linux's `ntfs3`

Linux `ntfs3` driver · seen on 6.12.0 · most faults are still in the code of 6.12.123, 6.18.70 and 7.4

- **Symptom:** a file written to an NTFS drive looks right until the drive is mounted again. Then part of it
  reads as zeros, holds other data or gives an I/O error. The write itself often reported no error.
- **Cause:** several separate mistakes in how `ntfs3` records a file's size and location. Compressed files,
  sparse files and nearly full drives run into most of them, but ordinary files are affected too.
- **Fix:** partial. Newer kernels have [some of the fixes](#which-kernels-have-which-fix), but no kernel checked has
  them all.
  - **Workarounds for users:** mount NTFS drives read-only with `ntfs3`, and write to them with another driver or from Windows.

**How sure this is:** the faults were reproduced on Linux 6.12.0 only, with its driver running as a library
instead of an ordinary mount. For later kernels the source was read on 2026-12-22 and nothing was run.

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
- Leave plenty of free space, and don't write to compressed files or folders.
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
| A file is shortened, synced, then appended to | The appended bytes read as zeros after a remount | Present | Code replaced in 7.0 by [099ef9ab9203][iomap], not tested |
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

### Crashes

| What triggers it | 6.12.y and 6.18.y | Newer kernels |
|---|---|---|
| A write past the part of a file that holds data | Only in 6.12.0 and 6.12.1: fixed by [045fff619312][seg0] | Fixed in 6.13 |
| A write to a compressed or sparse file whose list of clusters is split over several records | Fixed by [d7ea8495fd30][seg], in 6.12.96 and 6.18.39 | Fixed in 7.1 |

### Folders and failing drives

| What triggers it | What you get | 6.12.123 and 6.18.70 | 7.4 and mainline |
|---|---|---|---|
| A folder with thousands of files grows on a fragmented drive | Wrong flags in its record. `ntfs-3g` then refuses the volume | Present | Present |
| `rmdir` on a folder that can't be read | The folder is removed with the files in it | Present | Present |
| Listing a folder that can't be read in full | The list ends early without an error | Present | Present |
| Renaming over an existing file while the drive fails | The existing file is lost. The renamed one survives | Present | Present |

## Details

For maintainers, the functions involved and how each fault was shown on 6.12.0:

| Fault | Where | How it was shown |
|---|---|---|
| Record saved during a write | `ni_write_inode` stores the initialized size only if something else changed too | 9 of 10 runs lost data with 32 MiB of memory for the kernel. 0 of 30 did after the fix |
| Shortened, then appended | `ntfs_write_end` doesn't raise the initialized size when the buffer is already mapped | A fixed test |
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

Running `ntfs3` through LKL also has limits of its own, in memory and with compressed files. They don't apply to
an ordinary kernel and aren't listed.

## Tested on

- Linux 6.12.0's `ntfs3`, run as a library (LKL) behind a FUSE server on an ARM64 virtual machine, on image files
  of 16 to 64 MiB made with `mkntfs`. An ordinary kernel mount, a physical drive and Windows weren't tested.
- The kernel had 32 MiB of memory by default and wrote changes back every 0.1 s, not every 5 s as Linux normally
  does. Both make the first fault more likely than on an ordinary system.
- [Patches for 6.12.0](../../patches/README.md#linux-kernel-library) stopped every reproduced fault except the rename. The table above says which faults Linux
  itself has fixed.
- Source read for later kernels: 6.12.123, 6.18.70, 7.4 and mainline at `c912c0c963de`, all on 2026-12-22. Fix
  versions come from comparing the driver's source between releases. The developers' queue and mailing lists weren't
  searched for pending fixes.

## References

- [576248a34b92][trunc], "fs/ntfs3: handle attr_set_size() errors when truncating files", by Konstantin Komarov
- [a82fbf481513][4g], by Konstantin Komarov. Its title, "fs/ntfs3: reject SEEK_DATA and SEEK_HOLE past EOF early",
  doesn't mention the 4 GiB fix. For an older kernel, the two lines that add `(u64)` in `ntfs_compress_write` are
  the ones to take.
- [f223ebffa185][zero], "fs/ntfs3: Initialize new folios before use", by Bartlomiej Kubik
- [099ef9ab9203][iomap], "fs/ntfs3: implement iomap-based file operations", by Konstantin Komarov

[seg]: https://git.kernel.org/linus/d7ea8495fd30
[seg0]: https://git.kernel.org/linus/045fff619312
[trunc]: https://git.kernel.org/linus/576248a34b927e93b2fd3fff7df735ba73ad7d01
[4g]: https://git.kernel.org/linus/a82fbf481513a9546c06c4120571f75555c04581
[zero]: https://git.kernel.org/linus/f223ebffa185cc8da934333c5a31ff2d4f992dc9
[iomap]: https://git.kernel.org/linus/099ef9ab9203dff327f2d61e44773f9acbc01f13
