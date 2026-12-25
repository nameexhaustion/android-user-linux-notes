[Field guide](../../README.md) / [Linux](../README.md)

# System: sound, services and sandboxes

PipeWire, systemd, sockets and other parts below the programs.

| Symptom | Devices | Fix |
|---|---|---|
| [`lvcreate` fails with "No buffer space available"](large-socket-messages-fail-enobufs.md) | TB522FU, PKM110 | Partial. In the program: send at most 64 KiB a message |
| [An embedded PipeWire server crashes when the next client connects](pipewire-startup-thread.md) | TB710FU | In the app's PipeWire: copy the user name |
| [Go programs crash in a sandbox that handles system calls with SIGSYS](go-programs-crash-under-seccomp-sigsys-handler.md) | YLE-W09, PKM110 | In the sandbox: use a stack of its own, and restore `x28` |
| [Programs keep running after a terminal tab closes](closing-terminal-leaves-programs-running-blocked-read.md) | TB336FU | In the terminal app: wake the thread that reads the terminal before you count on the hang-up |
| [`systemctl --user` fails, or sockets disappear, when systemd runs without logind](systemctl-user-fails-without-logind.md) | PKM110 | In the units: set the runtime folder, don't mount over it, and join the existing bus |
| [Linux programs have no internet after a change of Wi-Fi](no-dns-after-changing-wifi-resolv-conf.md) | Not recorded | In the host app: rewrite `/etc/resolv.conf` when the network changes. **Workarounds for users:** write a reachable server into it |
| [Linux programs show UTC](linux-programs-on-android-show-utc-time.md) | Not recorded | In the host app: link `/etc/localtime` to Android's zone (no test recorded). **Workarounds for users:** run `dpkg-reconfigure tzdata` |
| [A program crashes at exit after it used a custom Vulkan driver](program-crashes-at-exit-after-vulkan-driver-unloaded.md) | Not recorded | In the driver: link with `-z nodelete` |
| [Installing Flatpak or GNOME Software pulls in systemd, or leaves polkit out](installing-flatpak-or-polkit-pulls-in-systemd.md) | YLE-W09 | Install a small empty package that provides `logind` |
| [ALSA programs are silent in a container, or `snd_pcm_open` fails with error -6](alsa-programs-silent-without-pipewire-plugin.md) | Not recorded | Install `pipewire-alsa` and `pipewire-bin` |
| [`process_vm_readv` takes 1 to 10 ms at times in programs with many threads](process-vm-readv-stalls-behind-mmap-lock.md) | CPH2343 | In the tool: read directly inside the same process, and recover from faults |
| [SSH connects, then stops with "Connection timed out during banner exchange"](ssh-times-out-during-banner-exchange-ipqos-ef.md) | CPH2343, TB336FU | On the server: set `IPQoS cs0` |
| [`utimensat` with `AT_EMPTY_PATH` fails with `EINVAL`, so files keep the wrong time](utimensat-at-empty-path-einval-before-linux-5-8.md) | CPH2343 | In the program: call `futimens`. The flag needs Linux 5.8 |
| [Audio crackles while the system is busy](pipewire-audio-crackles-when-system-is-busy.md) | PKM110 | In PipeWire's configuration: `pulse.min.req = 1024/48000`, for about 40 ms more delay |
| [A service with `ProtectKernelTunables=yes` can still write to `/sys`](systemd-protectkerneltunables-leaves-sys-writable.md) | Not device-specific | Fixed in systemd 259.12, 260.8, 261.6, 262.3 and 263. **Workarounds for users:** until then, set `BindReadOnlyPaths=/sys` for the service |
| [`lsblk -f` shows no filesystem type in a container](lsblk-shows-no-filesystem-type-without-udev.md) | Not device-specific | None known in `lsblk`. **Workarounds for users:** run `lsblk -f --properties-by blkid` |
| [`fusermount3 -u` fails with "failed to open /etc/mtab", or `lvresize -r` stops without a message](fusermount3-lvresize-fail-without-etc-mtab.md) | PKM110 | In the environment: create the link. **Workarounds for users:** run `sudo ln -s ../proc/self/mounts /etc/mtab` |
| [On Ubuntu, `mount -o ro=recursive` leaves the mounts inside a folder writable](ubuntu-mount-ro-recursive-leaves-submounts-writable.md) | Not device-specific | In a program: call `mount_setattr` directly. **Workarounds for users:** make each mount inside read-only by itself |
| [GTK apps abort at their first icon: "Loader process exited early with status '1'"](gtk-apps-abort-glycin-bwrap-loader-exited-early.md) | CPH2343 | In the layer that runs the programs: refuse new namespaces with `EPERM`. **Workarounds for users:** put a stand-in for `bwrap` first in `PATH` |
| ["Error sending credentials: … Operation not permitted": GTK programs can't reach D-Bus](gdbus-error-sending-credentials-not-permitted.md) | CPH2343 | In the layer that changes user IDs: send the real ones |
| [Flatpak installs fail with "Could not unmount revokefs-fuse filesystem"](flatpak-could-not-unmount-revokefs-fuse.md) | PKM110 | In Flatpak: report the failed mount (not tried). **Workarounds for users:** set `FLATPAK_DISABLE_REVOKEFS=1` for its system helper |
| [Flatpak apps open 25 seconds late](flatpak-pipewire-apps-start-25-seconds-late-rtkit.md) | PKM110 | In the Linux system: remove `rtkit`, or let its start fail at once |
| [No host is found after `apt install systemd` in a container](installing-systemd-breaks-dns-systemd-resolved.md) | Not recorded | None needed in systemd. **Workarounds for users:** remove `systemd-resolved` and write `/etc/resolv.conf` again |
| [Every seccomp filter makes system calls slower](seccomp-filters-slow-every-system-call.md) | PKM110 | In the sandbox: add each filter once, without rules on arguments of frequent calls |
| [The picture runs ahead of the sound with a custom PipeWire output](pipewire-video-ahead-of-sound-sink-latency.md) | Not recorded | In the plugin: publish the measured delay as the port's `Latency` |
| [Every program hangs when it connects to a small PipeWire server](pipewire-clients-hang-no-access-module.md) | Not recorded | In the server's configuration: load `libpipewire-module-access` |
| ["Unable to detect what device /dev/video0 is": a camera works in browsers but not in `v4l2-ctl`](virtual-camera-not-found-without-sysfs-udev.md) | CPH2343 | In the container: provide sysfs and udev entries (not tried). **Workarounds for users:** use a program that opens the file directly |

What Android refuses to a Linux program: [the app sandbox](../../android/app-sandbox/README.md).
