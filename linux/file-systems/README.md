[Field guide](../../README.md) / [Linux](../README.md)

# File systems

Faults in Linux's own file system drivers and FUSE, found while using drives from a Linux kernel run inside an app. They are not specific to Android.

| Symptom | Devices | Fix |
|---|---|---|
| [Files on an NTFS drive lose data after writing with `ntfs3`](ntfs3-loses-data-on-ntfs-drives.md) | Not device-specific | Partial: newer kernels have some fixes. **Workarounds for users:** mount the drive read-only with `ntfs3`, and write with another driver or from Windows |
| [`ntfs3` mounts a hibernated Windows drive for writing](ntfs3-writes-to-hibernated-windows-drive.md) | Not recorded | In the program that mounts it: check `hiberfil.sys` first. **Workarounds for users:** shut Windows down fully |
| [Small files on a UDF drive lose their contents when they grow](udf-inline-file.md) | Not device-specific | Fixed in Linux, commit `62333e480d12`, and in 6.12.y |
| [Gaps in exFAT files contain pieces of other files](exfat-writes-old-data-into-file-gaps.md) | Not device-specific | Fixed in Linux, commit `98e2fb26d1a9`, and in 6.12.y |
| [`cp` makes a copy full of zeros on ext2 or ext3](cp-copies-zeros-ext2-ext3-sparse-file.md) | Not recorded | Fixed in Linux 7.4, 6.18.63 and 6.12.117. **Workarounds for users:** run `sync` before copying (not tested) |
| [Data is gone after a power cut although `fsync` succeeded, on ext2 or ext4 without a journal](fsync-loses-data-ext2-ext4-without-journal.md) | Not recorded | Fixed in Linux 7.0, 6.18.21 and 6.12.80. **Workarounds for users:** eject the drive properly |
| [A btrfs drive no longer mounts after a power cut ("invalid nlink")](btrfs-does-not-mount-after-power-cut-moved-folder.md) | Not recorded | Fixed in Linux 6.19, 6.18.3 and 6.12.64 |
| [An emptied, synced file has its old size after a power cut on btrfs](btrfs-truncated-file-returns-to-old-size-after-power-cut.md) | Not recorded | Fixed in Linux 7.0, 6.18.24 and 6.12.114 |
| [Data on a UDF drive is wrong after a file was made longer with `ftruncate`](udf-loses-data-written-after-growing-file.md) | Not recorded | In the kernel: round up the last real extent. The patch is tested but not upstream |
| [Copying many small files to a FAT stick is slow](copying-many-files-to-usb-stick-slow-vfat-flush.md) | Not device-specific | In the program that mounts it: leave out `flush`. **Workarounds for users:** mount it without `flush`, and always unmount before pulling it out |
| [`.fuse_hidden` files stay on a drive](fuse-hidden-files-stay-after-deleting-open-file.md) | Not device-specific | In the FUSE server: remove them with its own rights. **Workarounds for users:** delete leftovers that no program has open |
| [`lklfuse` panics when it mounts an EROFS image](lkl-erofs-mount-panics-compression.md) | Not device-specific | Build LKL with `CONFIG_EROFS_FS_ZIP` off. Compressed images can't be read then |
| [A file's change time stays old after `setxattr` on f2fs](file-change-time-not-updated-by-setxattr-f2fs.md) | CPH2343 | Linux 6.6 or later. In a program: change the owner to the same owner afterwards |
| [Wine or Samba needs folders that ignore upper and lower case](case-insensitive-folders-in-android-app-casefold.md) | YLE-W09, CPH2343 | In the app: set the casefold flag (`chattr +F`) on the empty folder |

Drives and files as Android apps see them: [storage and USB](../../android/storage-and-usb/README.md).
