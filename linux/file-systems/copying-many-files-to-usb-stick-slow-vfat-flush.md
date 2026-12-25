---
component: Linux vfat, mounted with the flush option
status: workaround-tested
---

# Copying many small files to a FAT USB stick is slow because every close waits 0.1 s

Linux 6.12 · vfat (FAT32) mounted with `flush`

- **Symptom:** copying thousands of small files to a FAT stick takes minutes, whatever their size. The
  same copy to an exFAT, NTFS or ext4 drive takes seconds.
- **Cause:** desktops that mount through udisks add the `flush` option to FAT drives. With it, Linux
  sleeps for a fixed 100 ms each time a file that was open for writing is closed.
- **Fix:** in the program that mounts the drive: leave out `flush`. Linux treats the slowness as intended for this
  option, so a kernel change is one to carry yourself.
  - **Workarounds for users:** mount the stick without `flush`, and always unmount it before pulling it out.

## What to do

**If you build your own kernel,** only the sleep needs to go. `flush` can keep starting the writes at each close. Don't expect
Linux to take this: a report about slow copies with `flush` was closed as [intended](#references).

**As a user,** unmount the stick, then mount it by hand (replace `sdX1` with its partition):

```sh
sudo mount -t vfat -o uid=$(id -u),gid=$(id -g) /dev/sdX1 /mnt
# copy, then
sudo umount /mnt
```

Without `flush`, the files wait in memory for longer before they are written, so a stick pulled out
early loses more. Copying one archive also avoids the wait, because it is charged per file.

## How to check

`findmnt -no OPTIONS <mount point>` lists `flush`. Then time `touch` on 100 new files: 10 s or more
points to this wait.

## Details

The sleep is `io_schedule_timeout(HZ/10)` in `fat_file_release` (`fs/fat/file.c`). By that point the
writes have already been started, and the sleep doesn't wait for them to finish.

These times come from a build with only the sleep removed and `flush` kept. One run each:

| On vfat | With the sleep | Without |
|---|---:|---:|
| `touch` of 400 files | 88 s | 0.4 s |
| 400 small files written | 88 s | 0.5 s |
| `cp -a` of 2,000 files | 441 s | 3.5 s |

The 2,000 files took 2 to 5 s on ext4 and NTFS.

The change has a cost: a close no longer lasts until the data has probably been written. A stick pulled
out within 0.1 s of the copy ending may lack its last file.

## Tested on

- Linux 6.12 filesystem code, run as a library (LKL) behind a FUSE server in xp. That client closes each new
  file twice, so it waited about 0.2 s per file.
- An ordinary desktop mount was not timed. From the kernel source, expect about 0.1 s per file.
- Mounting without `flush` was measured only for the number of writes, not for time.
- Later kernels were not checked.

## References

- Linux: [bug 198605](https://bugzilla.kernel.org/show_bug.cgi?id=198605) reports slow copies with `flush` and was closed as
  intended behaviour. It blames the extra metadata writes for each file and doesn't mention the 100 ms wait.

**Patches from xp:** [fat-release-no-sleep](<../../patches/lkl/fat-release-no-sleep.patch>)

**Also searched as:** udisks2 · flash drive
