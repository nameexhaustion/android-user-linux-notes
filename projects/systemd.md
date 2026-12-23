[Field guide](../README.md) / [Projects](README.md)

# systemd and util-linux: known faults

xp runs systemd inside an app, next to Android's own init. xp carries no patch for it.

## In systemd or util-linux

| Symptom | Devices | Fix |
|---|---|---|
| [A service with `ProtectKernelTunables=yes` can still write to `/sys`](../linux/system/systemd-protectkerneltunables-leaves-sys-writable.md) | Not device-specific | Fixed in systemd 259.12, 260.8, 261.6, 262.3 and 263. **Workarounds for users:** until then, set `BindReadOnlyPaths=/sys` for the service |
| [`lsblk -f` shows no filesystem type in a container](../linux/system/lsblk-shows-no-filesystem-type-without-udev.md) | Not device-specific | None known in `lsblk`. **Workarounds for users:** run `lsblk -f --properties-by blkid` |
| [On Ubuntu, `mount -o ro=recursive` leaves the mounts inside a folder writable](../linux/system/ubuntu-mount-ro-recursive-leaves-submounts-writable.md) | Not device-specific | In a program: call `mount_setattr` directly. **Workarounds for users:** make each mount inside read-only by itself |
| [`systemctl --user` fails, or sockets disappear, when systemd runs without logind](../linux/system/systemctl-user-fails-without-logind.md) | PKM110 | In the units: set the runtime folder, don't mount over it, and join the existing bus |
| [Installing Flatpak or GNOME Software pulls in systemd, or leaves polkit out](../linux/system/installing-flatpak-or-polkit-pulls-in-systemd.md) | YLE-W09 | Install a small empty package that provides `logind` |

## In the program that hosts them

| Symptom | Devices | Fix |
|---|---|---|
| [systemd kills journald or logind with "Watchdog timeout" after the app was in the background](../android/app-sandbox/systemd-watchdog-timeout-after-app-was-frozen.md) | TB336FU | In the host app: start systemd with `--service-watchdogs=no`. **Workarounds for users:** turn the watchdogs off with one command |
