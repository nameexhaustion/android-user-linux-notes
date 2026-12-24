---
devices: [TB336FU, PKM110, CPH2343, TB710FU, YLE-W09]
component: Android's SELinux policy for apps
status: workaround-tested
---

# docker build, sudo, runc, sshd or a systemd unit fails with "Permission denied" (EACCES) in an Android app

▤ Lenovo TB336FU · Android 15 (ZUI 17) · MediaTek MT6835 · Mali-G57<br>
📱 OPPO PKM110 · Android 16 (ColorOS 16) · Dimensity 8350 · Mali-G615<br>
📱 OPPO CPH2343 · Android 13 (ColorOS 13) · Snapdragon 695 · Adreno 619<br>
▤ Lenovo TB710FU · Android 16 (ZUXOS 1.5) · Snapdragon 8 Gen 3 · Adreno 750<br>
▤ Honor YLE-W09 · Android 16 (MagicOS 10) · Snapdragon 8 Gen 5 · Adreno 829

- **Symptom:** a Linux program stops with `Permission denied`, although it asked only for something
  optional.
- **Cause:** Android refuses the request with `EACCES`. These programs go on without the feature when Linux
  answers "not supported" or "no such file", but treat `EACCES` as a real error.
- **Fix:** in an app that hosts Linux programs: change the answer to the one in the table.

## What to do

| Program and message | Refused request | Answer that works |
|---|---|---|
| A systemd unit with `StateDirectory=`, `CacheDirectory=` or `LogsDirectory=` exits with status 238, 239 or 240 | the ioctls `FS_IOC_FSGETXATTR` and `FS_IOC_GETFLAGS` | `ENOTTY` |
| `docker build`: `open /proc/pressure/cpu: permission denied` | reading `/proc/pressure` | a file with zeros. `ENOENT` is tolerated too |
| `sudo` stops at its audit message | an audit netlink socket | `EPROTONOSUPPORT` |
| `runc`: `unable to mod keyring permissions` | `keyctl(KEYCTL_SETPERM)`, after joining a session keyring had worked | `ENOSYS` for the join |
| `sshd`: `chmod(/dev/pts/0, 0620) failed`, and the session closes. `mesg` fails too | `chmod` on the program's own terminal | success |
| A BitTorrent client using libtorrent finds no trackers or peers | `if_nametoindex`, which asks on an `AF_UNIX` socket | ask again on an `AF_INET` socket |
| `docker run`: `failed to update /proc/self/oom_score_adj: Permission denied` | the write, when the value is lower than Android allows | success. Remember the value for later reads |
| Podman, when a container gets `/dev` | `stat` on names in `/dev/dma_heap`, which the folder does list | leave these names out of the listing |
| `systemd-detect-virt --vm`: `Permission denied` | reading `/proc/device-tree/hypervisor/compatible`, opening `/proc/device-tree`, and `/sys/hypervisor` | `ENOENT` for all three. It then says `none` |
| Flatpak: `Not sharing /sys/dev with sandbox: Permission denied`. Its apps then [draw without the GPU](../../graphics/mesa/flatpak-zink-failed-to-choose-pdev.md) | `access` with `R_OK` on `/sys/dev` and `/sys/devices` | success, for these two folders only. Listing them can still fail |
| `sudo`, which checks for SELinux | using `/sys/fs/selinux`, which exists | `ENOENT`, and no such line in `/proc/self/mounts` and `mountinfo` |

Four refusals have no such simple answer:

- **`link()` in the app's own data folder** gives `EACCES`. `dpkg` needs hard links, so the host app has to
  emulate them.
- **`prlimit` on another process** gives `EACCES`, even for the caller's own child. `runc` does this.
- **`cp --reflink=always`**, which shares a file's data instead of copying it (the ioctl `FICLONE`), gives `EACCES` on
  the device's own F2FS storage. Whether Android's rules or the file system refuse it wasn't found out. Make an ordinary
  copy after this error too. No program was seen failing because of it.
- **Files in `/proc` that describe the whole device** can't be read, among them `/proc/stat`,
  `/proc/uptime`, `/proc/loadavg`, `/proc/version` and `/proc/net/dev`. A host app has to supply its own:
  - `stat`: idle processors since the start, and the right `btime`.
  - `uptime`: from `clock_gettime(CLOCK_BOOTTIME)`.
  - `loadavg`: from `sysinfo()`, whose load values are 65536 for 1.0.

## How to check

```sh
strace -f <program> 2>&1 | grep EACCES
```

The last refusal before the error message is usually the one.

## Tested on

Each case was seen while xp ran the program:

| Case | Device |
|---|---|
| systemd directories | TB336FU |
| `docker build` | PKM110, CPH2343, TB710FU |
| `sudo`, `sshd`, `link()`, files in `/proc` | CPH2343 |
| `runc` and the keyring, `prlimit`, `docker run` | YLE-W09 |
| `FICLONE` | YLE-W09, PKM110 |
| `systemd-detect-virt --vm` | YLE-W09 |
| Flatpak and `/sys/dev` | PKM110 |
| `if_nametoindex`, Podman with `/dev` | device not recorded |

The answer for `docker build` was tested on the two phones only. The one for Flatpak was tested on the PKM110 and the TB336FU: with a
GPU driver supplied as well, a test inside the sandbox drew on the GPU. Other Android versions may refuse more or less.

## References

- droidc: [issue 147](https://github.com/droidc-dev/droidc/issues/147) reports Red Hat's `sshd` refusing logins for the same reason, on the audit
  socket.

**Also searched as:** `status=238` · `status=239` · `status=240`
