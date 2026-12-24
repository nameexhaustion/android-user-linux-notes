---
component: Linux kernel UDF filesystem
status: fixed-upstream
fixed_in: "Linux commit 62333e480d12, backported to linux-6.12.y as e1c26794945a"
---

# Small files on a UDF drive lose their contents when they grow

Linux 6.12.0 filesystem code · reproduced in an ARM64 virtual machine, not on a tablet

- **Symptom:** after a small file on a UDF volume is extended and the volume is mounted again, the
  file's original contents are zeros.
- **Cause:** UDF keeps a small file's data inside its inode. When the file outgrows it, Linux marks the
  data for writing but never allocates the block it needs.
- **Fix:** fixed upstream. Use Linux 7.3 or later (commit `62333e480d12`), or 6.12.112 or later in
  the 6.12 series (`e1c26794945a`).

## What to do

1. Update to a kernel that has the fix.
2. For a 6.12 tree without it, apply two stable patches in this order. Both applied unchanged:
   1. [5a2520f964c4](https://git.kernel.org/stable/c/5a2520f964c4f324fbaeb1881914aec956bbcfc2), a
      [move the fix depends on](https://git.kernel.org/linus/97e9d759a4193eabe4d8b6ecac093aac664c16e3);
   2. [e1c26794945a](https://git.kernel.org/stable/c/e1c26794945aea9614f3f08798efa5d37904ed8c), the
      [fix itself](https://git.kernel.org/linus/62333e480d12ab186f89fe2725b372d12f72d5eb).

## How to check

Use a disposable disk image, never a drive with data on it:

1. Write a 100-byte file to a UDF image.
2. Extend it to 300,000 bytes with `ftruncate`.
3. Unmount, mount again and read the first 100 bytes.

Zeros mean the fault is present. Use `ftruncate` as shown: a single write far past the end passed even
on the affected version.

## Details

The conversion from inode to block storage happens in `udf_expand_file_adinicb`.

A randomized test of 500 operations a run also passed before the fix, so it says nothing about this
fault. The steps above fail before the fix and pass after it.

## Tested on

- Linux Kernel Library, which runs Linux 6.12.0's filesystem code inside an ordinary program, in a
  virtual machine and in tests on a computer. No physical drive was tested on an Android device.

**Also searched as:** inline inode · remount
