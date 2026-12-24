---
component: util-linux lsblk without udevd
status: workaround-tested
---

# `lsblk -f` shows no filesystem type, label or UUID in a container or chroot

Linux without a running udevd · util-linux 2.41.3

- **Symptom:** `lsblk -f` lists the disks, but the FSTYPE, LABEL and UUID columns are empty.
- **Cause:** `lsblk` asks udev for these. Without udevd, udev's library returns an empty answer that
  counts as a success, so `lsblk` never goes on to read the disk itself.
- **Fix:** none known in `lsblk` itself. A script that calls it can add `--properties-by blkid`.
  - **Workarounds for users:** run `lsblk -f --properties-by blkid`.

## What to do

`--properties-by blkid` makes `lsblk` probe the disk, so it needs permission to read the device. Add
`sudo` if the columns stay empty.

To make plain `lsblk` work, the udev database needs an entry for the device. The output of
`blkid -p -o udev`, with `E:` in front of each line, in `/run/udev/data/b<major>:<minor>` is enough. Such
an entry goes stale when the disk is reformatted, so prefer the option.

## How to check

If `blkid -p /dev/<partition>` names the filesystem and `lsblk -f` doesn't, this is the cause. The missing
entry in `/run/udev/data/` confirms it.

## Details

`lsblk` tries its sources in the order `file,udev,blkid`. The udev library builds the device from `/sys`
even when its database has no entry, so the udev step "works" and the last one is never reached.
PARTUUID and the partition table type (PTTYPE) are lost the same way.

## Tested on

- Ubuntu with util-linux 2.41.3 inside xp, without udevd. An ordinary container behaves the same
  according to the source, but wasn't run separately.

## References

- util-linux: [issue 2459](https://github.com/util-linux/util-linux/issues/2459), open, reports empty types without systemd.
- util-linux: [pull request 3099](https://github.com/util-linux/util-linux/pull/3099) added `--properties-by`.

**Also searched as:** libudev
