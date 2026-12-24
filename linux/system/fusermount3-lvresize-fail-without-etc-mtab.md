---
devices: [PKM110]
component: libfuse's fusermount3 and LVM without /etc/mtab
status: observed
---

# `fusermount3 -u` fails with "failed to open /etc/mtab", or `lvresize -r` stops without a message, in a container

📱 OPPO PKM110 · Android 16 (ColorOS 16), Ubuntu base system without systemd

- **Symptom:** `fusermount3 -u` prints `failed to open /etc/mtab` and leaves the mount in place. LVM's
  `lvresize -r`, which also resizes the file system, exits with status 5 and doesn't say why.
- **Cause:** both read `/etc/mtab`, and the Ubuntu base image has no such file. On an ordinary installation systemd
  creates it at startup, but many containers and Linux environments on Android run no systemd.
- **Fix:** in the environment: create the link below if nothing has that name.
  - **Workarounds for users:** run `sudo ln -s ../proc/self/mounts /etc/mtab`.

## What to do

```sh
sudo ln -s ../proc/self/mounts /etc/mtab
```

This is the link that systemd makes, so it does no harm if you install systemd later. Without `-f`, `ln` leaves a file
that is already there alone.

If you build such an environment, check for the name without following links (`lstat`). A link that leads nowhere may be
there on purpose.

LVM has since stopped needing the file: a [change of 22 November 2026][lvm] reads `/proc/self/mounts` and prints an
error if that fails. It isn't in LVM 2.03.44, the newest release on 24 December 2026.

## How to check

```sh
ls -l /etc/mtab
```

"No such file or directory" means that this page applies.

## Details

A program can also unmount with the system call `umount2`, which doesn't look at `/etc/mtab`. That worked on the PKM110
while `fusermount3 -u` failed.

## Tested on

- `fusermount3 -u` failed in xp on the PKM110, 12 November 2026. On a Honor YLE-W09, where `/etc/mtab` was a link to
  `/proc/self/mounts`, it worked.
- `lvresize -r` failed in xp in December 2026. The device and the LVM version weren't recorded.
- xp now creates the link, and a test covers that. Neither command is on record as run again on the same system
  afterwards.

## References

- systemd: [`tmpfiles.d/etc.conf.in`](https://github.com/systemd/systemd/blob/main/tmpfiles.d/etc.conf.in) creates the link.
- libfuse: [`util/fusermount.c`](https://github.com/libfuse/libfuse/blob/master/util/fusermount.c), read on 24 December 2026,
  still opens `/etc/mtab`.

[lvm]: https://gitlab.com/lvmteam/lvm2/-/commit/c28e06f8e3af78a347bd26ddea662c005319d2e7

**Also searched as:** lvm exit status 5 · setmntent · mtab missing · ubuntu-base
