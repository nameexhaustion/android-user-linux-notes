---
component: mount (util-linux) as built by Ubuntu, option ro=recursive
status: workaround-tested
---

# On Ubuntu, `mount -o ro=recursive` leaves the mounts inside a folder writable

Not device-specific · Ubuntu 26.04 · util-linux 2.41.3

- **Symptom:** `mount -o remount,bind,ro=recursive` on a folder reports success. The folder becomes read-only, but
  a drive or other file system mounted inside it stays writable.
- **Cause:** the option needs a newer kernel call, `mount_setattr`. Ubuntu builds `mount` without support for it, because it
  broke deployments with MAAS, Ubuntu's tool for installing servers. `mount` then uses the old call, which can't include the mounts
  inside, and doesn't say so.
- **Fix:** in a program that sets up folders: call `mount_setattr` with `AT_RECURSIVE` directly.
  - **Workarounds for users:** make each mount inside the folder read-only by itself, as below.

## What to do

This makes a mounted folder and every mount inside it read-only, one at a time. As root:

```sh
findmnt -Rrn -o TARGET /folder | while read -r m; do
  mount -o remount,bind,ro "$m"
done
```

`/folder` must itself be a mount. If it isn't, run `mount --rbind /folder /folder` first. Names with spaces need more care, because
`findmnt -r` prints a space as `\x20`.

A mount added inside the folder later is writable again, unless you make it read-only too.

## How to check

`mount --version` lists the features it was built with. If `fd-based-mount` is missing, `ro=recursive` has this problem.

To see what is really read-only, look for `ro` on every line:

```sh
findmnt -R -o TARGET,VFS-OPTIONS /folder
```

## Details

| Command, as root | Exit status | Folder | Mount inside it |
|---|---|---|---|
| `mount -o remount,ro=recursive` | 0 | read-only | **writable** |
| `mount -o remount,bind,ro=recursive` | 0 | read-only | **writable** |
| `mount -o rbind,ro=recursive` | 0 | read-only | **writable** |
| `mount_setattr` with `AT_RECURSIVE`, called directly | – | read-only | read-only |

In a user namespace, the two bind forms did the same. The first form failed there with exit status 32 and changed nothing.

`strace` shows a single `mount` call and no `mount_setattr`. Ubuntu's package turns the support off with
`--disable-libmount-mountfd-support`. In util-linux's own code, the option does reach `mount_setattr` when the support is built
in. That was only read, not run.

## Tested on

- Ubuntu 26.04 with util-linux 2.41.3-3ubuntu2.4 and Linux 7.0, on an x86-64 virtual machine. Each command was run once, with
  one tmpfs mounted inside another. The workaround was run in a user namespace.
- Debian and other Ubuntu releases weren't checked.

## References

- Ubuntu: [bug 2037417](https://bugs.launchpad.net/maas-images/+bug/2037417), the MAAS problem named in the package's changelog.
- Linux manual: [mount_setattr(2)](https://man7.org/linux/man-pages/man2/mount_setattr.2.html).

**Also searched as:** rro · submount · read-only bind mount
