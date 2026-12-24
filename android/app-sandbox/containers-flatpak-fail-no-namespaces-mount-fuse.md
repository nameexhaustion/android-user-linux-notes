---
devices: [TB710FU, PKM110, CPH2343]
component: Android kernels without user namespaces, and Android's sandbox for apps
status: reproduced
---

# Docker, Podman, Flatpak, bubblewrap and AppImage fail in an Android app: no namespaces, mounts or FUSE

▤ Lenovo TB710FU · Android 16 (ZUXOS 1.5) · Snapdragon 8 Gen 3 · kernel 6.1<br>
📱 OPPO PKM110 · Android 16 (ColorOS 16) · Dimensity 8350 · kernel 6.1<br>
📱 OPPO CPH2343 · Android 13 (ColorOS 13) · Snapdragon 695 · kernel 5.4

- **Symptom:** in a Linux environment inside an Android app, `unshare -U true` fails with "Invalid argument".
  Containers, Flatpak, snap and `bwrap` stop at the start. `mount -o loop`, `sshfs` and AppImages fail too.
- **Cause:** two things. These kernels are built without user namespaces, which let an ordinary user build a sandbox.
  And Android lets no app mount a file system or open `/dev/fuse` or `/dev/loop*`.
- **Fix:** in the app that runs the Linux programs: emulate namespaces, mounts and FUSE. No setting turns them on.
  - **Workarounds for users:** unpack an AppImage instead of mounting it, copy files with `sftp` or `rsync` instead of
    `sshfs`, and run containers on another computer.

## What to do

**For an AppImage,** this needs no FUSE:

```sh
./Program.AppImage --appimage-extract
./squashfs-root/AppRun
```

An unpacked Obsidian started in 1.2 seconds on the PKM110. If the program is built on Chrome, it can then stop with
["No usable sandbox!"](chrome-electron-no-usable-sandbox.md).

**If you write an app that runs Linux programs,** these are the pieces to supply:

| Needed by | What Android refuses |
|---|---|
| Everything here | `unshare` and `clone` with `CLONE_NEW…`, `setns` |
| Containers, Flatpak, snap | `mount`, `umount2`, `pivot_root`, and overlay file systems |
| AppImage, `sshfs`, `rclone mount`, Flatpak's system-wide installs | `/dev/fuse` |
| `mount -o loop`, snap | `/dev/loop*` |
| Podman and Docker | writing to `/sys/fs/cgroup`, and firewall rules |
| `bwrap` | reading `/proc/sys/kernel/overflowuid`, `overflowgid` and `/proc/sys/user/max_user_namespaces` |

It can be done without root. With all of this emulated in xp, Podman and Docker passed the same set of tests on the
PKM110 and the CPH2343, and Flathub apps ran. Such an emulation is there to make programs work. It doesn't
protect one program from another as the kernel's namespaces do.

If you emulate only a part, refuse the rest clearly: answer `CLONE_NEW…` with `EPERM`. Programs know that answer. A
sandbox that is allowed its namespaces and then fails at `mount` makes
[GTK apps abort](../../linux/system/gtk-apps-abort-glycin-bwrap-loader-exited-early.md).

## How to check

```sh
unshare -U true && echo "user namespaces work"
ls -l /dev/fuse /dev/loop-control
```

What `bwrap` prints says how far it got:

| Message | Meaning |
|---|---|
| `Can't read /proc/sys/kernel/overflowuid` | Android hides the file. `bwrap` hasn't tried a namespace yet |
| `Creating new namespace failed, likely because the kernel does not support user namespaces` | `EINVAL`: the kernel has none |
| `No permissions to create a new namespace` | `EPERM`: a filter or a setting refused |
| `Failed to make / slave` | The namespace was made, but `mount` was refused |

## Details

**The kernel.** Google's standard configurations for Android kernels 5.15, 6.1, 6.12 and 6.18 don't turn on
`CONFIG_USER_NS`, whose default is off, and they switch `CONFIG_PID_NS` off. So a newer phone isn't likely to differ,
unless its maker changed that. The same files do turn on FUSE, loop devices and overlay file systems: there it is
Android's rules that keep apps out.

**The app's filter.** Android's system call filter for apps lets `unshare`, `setns` and `clone` through to the kernel.
It blocks `mount`, `umount2` and `chroot`, which
[ends the program with SIGSYS](programs-die-with-sigsys-bad-system-call.md) unless the host app catches it.

**adb's shell** has no user namespaces either.

[Landlock](landlock-enosys-on-android-kernels.md), another way to sandbox without root, is missing on many devices too.

## Tested on

- `unshare -U` gave `EINVAL` on all three devices, from an app and from adb's shell, on 29 September 2026. Newer
  kernels weren't tried.
- Podman and Docker ran in xp on 12 October 2026, and the Obsidian 1.15.0 AppImage on 12 November 2026.
- The kernel configurations, Android's filter lists and `bwrap`'s messages were read in their sources on 23 December
  2026.

## References

- Android: [kernel configuration for
  6.12](https://android.googlesource.com/kernel/common/+/refs/heads/android16-6.12/arch/arm64/configs/gki_defconfig),
  [calls blocked for
  apps](https://android.googlesource.com/platform/bionic/+/refs/heads/main/libc/SECCOMP_BLOCKLIST_APP.TXT)
- bubblewrap: [`bubblewrap.c`](https://github.com/containers/bubblewrap/blob/main/bubblewrap.c)
- AppImage: [errors about FUSE](https://docs.appimage.org/user-guide/troubleshooting/fuse.html)

**Also searched as:** `unshare: Invalid argument` · AppImages require FUSE to run
