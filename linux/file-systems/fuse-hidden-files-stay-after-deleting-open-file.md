---
component: FUSE servers on libfuse 3 that act with the caller's rights
status: workaround-tested
---

# `.fuse_hidden` files stay on a drive after an open file is deleted

FUSE filesystems · libfuse 3, high-level interface

- **Symptom:** files whose names start with `.fuse_hidden` stay in a folder and take up space, even
  after every program has closed them.
- **Cause:** libfuse renames a file that is deleted while open, and removes it at the last close. A
  server that carries out each request with its caller's rights can be refused at that point, because
  the closing request has no real caller.
- **Fix:** in the FUSE server: do this one removal with the server's own rights.
  - **Workarounds for users:** delete a leftover file once no program has the original open.

## What to do

**If you write a FUSE server** that switches to the caller's user before each operation:

- libfuse calls your `unlink` from inside the `RELEASE` request. The kernel sends that request with user
  and group 0 and no usable caller, so a server that copies those ends up without permission.
- Mark the release, and let an `unlink` of a `.fuse_hidden` name run with the server's rights only while
  that same request is being handled. A program's own `unlink` must never pass this way.
- When the server is told to stop, unmount FUSE and let `fuse_destroy` remove the remaining names before
  you shut down the storage underneath.

**If you find such a file,** first check whether a program still has the original open, for example with
`lsof`. In that case it is normal and goes when the program closes it. If nothing has it open, the file
is a leftover and can be deleted. A crash or an unplugged drive also leaves them.

## How to check

In a folder that only its owner may write to, open a file, delete it, then close it. List the folder with
`ls -a`, and again after unmounting and remounting.

## Details

The order at shutdown matters for data too. The tested server got `SIGTERM` with a file open, found the
inner filesystem busy, and stopped without writing out what was in memory. Closing the open files and
unmounting properly fixed that.

A folder that holds a hidden file can't be removed until the file is closed. `rmdir` answers "Directory
not empty".

## Tested on

- `lklfuse`, modified for xp so that it acts with the caller's rights. The leftovers appeared on ext4,
  vfat, exFAT and NTFS, and the change removed them on all four.
- Run on an ARM64 Ubuntu virtual machine. Other FUSE servers were not tested.

**Patches from xp:** [lklfuse-hidden-unlink](<../../patches/lkl/lklfuse-hidden-unlink.patch>)

**Also searched as:** EACCES · ENOTEMPTY
