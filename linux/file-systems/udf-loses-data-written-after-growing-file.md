---
component: Linux UDF file system, files extended with ftruncate
status: workaround-tested
---

# Data written to a UDF drive is wrong or zero after the file was made longer with `ftruncate`

Linux 6.12.0 and 6.12.122 · UDF

- **Symptom:** a program closes a file on a UDF volume, opens it again, makes it longer with `ftruncate` and
  writes further on. Everything looks right until the volume is mounted again. Then part of the new data is
  wrong or zero.
- **Cause:** closing the file can leave an empty block at the end of its list of extents. When the file grows,
  `udf_extend_file` takes it for a file without extents and doesn't round up the real last one. Everything after
  that lands at the wrong place.
- **Fix:** in the kernel, `fs/udf/inode.c`: look for the last real extent before the empty block, and round that
  up. [This patch](../../patches/lkl/udf-extend-empty-indirect.patch) does that and passed the tests below. It hasn't been sent to the kernel's developers yet.

## What to do

1. **In the kernel:** `udf_delete_aext` leaves the empty indirect extent block, and `udf_extend_file` misreads
   it. Fix the second, because existing volumes can already contain such blocks.
2. **Check important files** on a UDF volume after you have unmounted it and mounted it again. A comparison
   before that reads the copy in memory and finds nothing.
3. Restore files that are already wrong from another copy. The patch doesn't repair them.

No way to avoid it without a changed kernel was tested.

## How to check

A few writes by hand rarely show it. Test on a disk image: write many files in small pieces, so that their
extent lists fill a block. Close them, open them again, extend them with `ftruncate` and write past the old end.
Then unmount, mount and compare them.

## Details

| Test on ARM64 | Without the patch | With it |
|---|---|---|
| Files grown around extent block limits, 512-byte blocks | 23 of 708 wrong | 0 |
| The same with 2,048-byte blocks | 6 of 456 wrong | 0 |
| 1,000 random sequences of operations | 2 with wrong data | 0 |

The random sequences also left volumes with wrong block counts or lost blocks: 124 without the patch and 111
with it. That is another fault, and its cause isn't known.

The patch made no measurable difference to the speed of large writes or many small appends.

## Tested on

- Linux 6.12.0's own file system code, run in an ordinary program (Linux Kernel Library behind FUSE), 22
  December 2026. 6.12.122 has the fault too.
- The code in Linux's main branch was the same on 23 December 2026. It was only read there, not run.
- An ordinary kernel mount and a physical drive weren't tested.

## See also

[Small UDF files that lose their contents when they grow](udf-inline-file.md) is another fault, with a fix in
current kernels.

**Patches from xp:** [udf-extend-empty-indirect](<../../patches/lkl/udf-extend-empty-indirect.patch>)

**Also searched as:** allocation extent descriptor
