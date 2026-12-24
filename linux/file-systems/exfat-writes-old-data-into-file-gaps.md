---
component: Linux exFAT driver
status: fixed-upstream
fixed_in: Linux commit 98e2fb26d1a9, backported to linux-6.12.y as 942c6f91ab8d
---

# Gaps in exFAT files contain pieces of other files

Linux 6.12.0 · exFAT

- **Symptom:** after a program extends a file on an exFAT drive and writes further on, the skipped part holds
  data from other files where it should read as zeros.
- **Cause:** the kernel didn't clear new memory before writing the gap, so whatever that memory held before went
  to the drive.
- **Fix:** update to a kernel with the fix. 6.12.10 is the first 6.12 release with it, as commit
  [942c6f91ab8d](https://git.kernel.org/stable/c/942c6f91ab8d82a41650e717940b4e577173762f).

## What to do

Update the kernel. Files written before keep their contents, so copy an affected file again from its source. A
stick you passed on may hold pieces of other files in such gaps.

If you maintain a 6.12-based kernel, apply the stable commit. It applied unchanged to 6.12.0. The original is
[98e2fb26d1a9](https://git.kernel.org/linus/98e2fb26d1a9eafe79f46d15d54e68e014d81d8c), "exfat: fix the new buffer
was not zeroed before writing", by Yuezhang Mo.

## How to check

Use a test image, not a drive with data on it. Create a file, extend it with `ftruncate`, write some bytes well
past the old end, and read the gap. Any byte other than zero is the bug. The gap can also be zero by luck,
so repeat this after writing other files.

## Details

`exfat_extend_valid_size` in `fs/exfat/file.c` passed new buffers on without zeroing the part it skipped. A random
test of writes, truncations and remounts failed for all 10 sequences before the fix. Afterwards none of 200 failed,
and `fsck.exfat` found nothing wrong.

## Tested on

- Linux 6.12.0's filesystem code, run as a library (LKL) behind a FUSE server, on virtual machines. An
  ordinary kernel mount and a physical drive were not tested.
- Through a mounted image, the fault needed `ftruncate` before the later write. A single write far past the end came out
  right there, but not when sent to the server directly.
- Other 6.x versions were not tested.

## See also

[Small UDF files lose their original contents after growth](udf-inline-file.md), found in the same review.

**Also searched as:** `folio_zero_new_buffers` · stale data
