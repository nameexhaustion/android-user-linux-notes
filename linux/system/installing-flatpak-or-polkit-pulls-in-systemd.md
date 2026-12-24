---
devices: [YLE-W09]
component: Debian and Ubuntu packages of polkit, Flatpak and GNOME Software
status: workaround-tested
---

# Installing Flatpak or GNOME Software pulls in systemd, or leaves polkit out

▤ Honor YLE-W09 · Android 16 (MagicOS 10), Ubuntu 26.04

- **Symptom:** on Ubuntu without systemd, as in a container or `chroot`, `apt install polkitd` brings systemd and
  about 400 packages. Or `apt install flatpak` leaves polkit out, and installing apps for the whole system then fails.
- **Cause:** `polkitd` needs a package that provides `logind`. Only `libpam-systemd` does, and that needs systemd.
- **Fix:** install a small empty package that provides `logind` and `default-logind`.

## What to do

Only do this where logind can't run anyway.

1. Build the empty package:

   ```sh
   mkdir -p no-logind/DEBIAN
   cat > no-logind/DEBIAN/control <<'EOF'
   Package: no-logind
   Version: 1.0
   Architecture: all
   Maintainer: local <root@localhost>
   Provides: logind, default-logind
   Description: Says that this system needs no logind
   EOF
   dpkg-deb --root-owner-group --build no-logind no-logind_1.0_all.deb
   ```

2. Install it together with a second package, which keeps systemd from coming in for the creation of system users:

   ```sh
   sudo apt install ./no-logind_1.0_all.deb systemd-standalone-sysusers
   ```

3. Install the programs. Read the list of packages before you agree:

   ```sh
   sudo apt install flatpak polkitd
   ```

You can still switch to systemd later. `libpam-systemd` installs beside the empty package, and apt replaces
`systemd-standalone-sysusers`, which conflicts with systemd.

polkit and GNOME Software also need a running system bus (`dbus-daemon --system`). Without one, GNOME Software closes at
once with "Error getting system bus". Before Flatpak 1.18, `flatpak install` ends with "Could not connect: No such file
or directory". Start one with
`sudo mkdir -p /run/dbus && sudo dbus-daemon --system` (not tried in this form).

**GNOME Software's "Restart & Update" does nothing** for apt packages without systemd. It leaves the update to a service
that systemd runs at the next boot. Use `sudo apt upgrade` instead. Updates of Flatpak apps work.

If installs then fail with "Could not unmount revokefs-fuse filesystem", see
[Flatpak without FUSE](flatpak-could-not-unmount-revokefs-fuse.md). If apps open 25 seconds late, see
[RealtimeKit never answers](flatpak-pipewire-apps-start-25-seconds-late-rtkit.md).

## How to check

`apt-get -s install flatpak polkitd` shows what would be installed, without doing it.

## Details

Flatpak only recommends polkit. When a recommended package can't be installed without a conflict, apt leaves it out
quietly. That happened here because `systemd-standalone-sysusers` was already installed. GNOME Software's support for
apt packages (`gnome-software-plugin-deb`) went missing the same way.

| Installing Flatpak, GNOME Software and its Flatpak support | Packages |
|---|---|
| With systemd | 414 |
| With the empty package | 64 |

`rtkit` depends on systemd directly, so this doesn't help there.

## Tested on

- Ubuntu 26.04 in xp, 24 October 2026, with a package of the same content under another name. GNOME Software 50 then
  installed and removed both Flatpak and apt packages.
- The "Could not connect" error was seen on an OPPO CPH2343 on 12 October 2026, and went away once a system bus ran.
  That Flatpak 1.18 goes on without one was read in its
  [source](https://github.com/flatpak/flatpak/commit/9a813ffba053), not tried.
- The package above was built, but not installed. Debian was not tested.

**Also searched as:** PackageKit
