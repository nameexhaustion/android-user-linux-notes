---
component: EROFS in a Linux kernel without an MMU, such as the Linux Kernel Library
status: workaround-tested
---

# `lklfuse` panics when it mounts an EROFS image, even an uncompressed one

Linux Kernel Library (LKL) based on Linux 6.12.0 · seen on an ARM64 build machine, not on a tablet

- **Symptom:** the kernel inside `lklfuse` panics in `vmap` when it opens any EROFS image. The mount may seem to succeed
  first. It then disconnects at the first access.
- **Cause:** with EROFS compression built in, the driver prepares its decompression buffers while it mounts, whatever the image
  holds, and maps them with `vmap`. LKL is built without an MMU by default, and there `vmap` always stops the kernel.
- **Fix:** build LKL with `CONFIG_EROFS_FS_ZIP` off. Compressed EROFS images can't be read then.

## What to do

1. Turn the option off in the configuration you build LKL with:

   ```sh
   scripts/config --file arch/lkl/configs/<your config> --disable EROFS_FS_ZIP
   ```

   It is on by default as soon as EROFS is.
2. Check the finished `.config`: `CONFIG_EROFS_FS_ZIP=y` must not be in it.
3. Tell people that compressed images aren't supported. Mounting one now fails with a message that compression is
   disabled, not with a panic.

LKL also has an MMU option (`CONFIG_MMU`, off by default). Whether EROFS compression works with it wasn't tested.

## How to check

Make a plain image with `mkfs.erofs` and no `-z`, mount it with `lklfuse` and `-o type=erofs,ro`, and list its root folder. If the server
ends with a panic that names `vmap`, this is the cause.

## Details

An image without a list of compression methods is taken as a possible LZ4 image. So `z_erofs_parse_cfgs` sets up LZ4 for it,
and `z_erofs_gbuf_growsize` calls `vmap`. Without an MMU, `vmap` in `mm/nommu.c` is a `BUG()`. Mainline Linux had the same
`vmap` call and the same `BUG()` on 24 December 2026. This path comes from reading the source. The panic in `vmap` was seen.

`ntfs3` [runs into the same `BUG()`](../../projects/lkl.md#ntfs3-inside-lkl) with compressed files.

## Tested on

- LKL commit `d0f76a77e8c2` on ARM64 Ubuntu, 29 November 2026. The panic came through xp and through the computer's own
  FUSE.
- With the option off, a plain image passed reading, running a program, memory mapping, mounting again and `fsck`. LZ4
  images were refused. A later build gave the same two results on 10 December 2026.
- Newer LKL versions and Android devices weren't tested.

**Also searched as:** no-MMU · kernel panic
