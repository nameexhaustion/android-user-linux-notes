---
component: Linux ntfs3 driver
status: observed
---

# Linux's `ntfs3` mounts a hibernated Windows drive for writing

Linux `ntfs3` driver · mainline source read on 23 December 2026

- **Symptom:** none at first. A drive whose Windows is hibernated mounts normally and accepts writes. When Windows
  resumes, it still holds its old view of the drive, so files can be damaged.
- **Cause:** `ntfs3` doesn't look for a saved Windows session. `ntfs-3g` does, and refuses to mount such a drive for
  writing.
- **Fix:** in the program that mounts drives: check `hiberfil.sys` first, and mount read-only if Windows is
  hibernated.
  - **Workarounds for users:** shut Windows down fully before writing to its drive from Linux, or mount it read-only.

**How sure this is:** the missing check was read in the source. We didn't damage a Windows drive to prove the result.

## What to do

**For users.** Fast Startup makes an ordinary Windows shutdown a partial hibernation. `shutdown /s /t 0` in
Windows, or **Restart**, ends the session completely. To only read the drive:

```sh
sudo mount -t ntfs3 -o ro /dev/sdX1 /mnt
```

**For programs that mount drives.** Mount read-only first and look at `hiberfil.sys` in the drive's root folder:

| `hiberfil.sys` | `ntfs-3g` | xp |
|---|---|---|
| Doesn't exist | Writable | Writable |
| Shorter than 4,096 bytes | Refuses | Read-only |
| Starts with `hibr` or `HIBR` | Refuses | Read-only |
| First 4,096 bytes are all zero | Writable | Writable |
| Anything else | Writable | Read-only |

If it is safe, remount for writing. `ntfs3` can do that in place, without mounting twice.

## Tested on

- xp's check, with disk images on an arm64 Linux VM and the Linux 6.12 driver running as a library. An image
  with `hibr` in `hiberfil.sys` mounted read-only and refused a new file. One with zeros mounted writable.

## References

- ntfs-3g: [`ntfs_volume_check_hiberfile`](https://github.com/tuxera/ntfs-3g/blob/edge/libntfs-3g/volume.c)
- [Files on an NTFS drive lose data after writing with `ntfs3`](ntfs3-loses-data-on-ntfs-drives.md), a separate problem

**Patches from xp:** [ro-fallback](<../../patches/lkl/ro-fallback.patch>)

**Also searched as:** Windows is hibernated, refused to mount · dual boot
