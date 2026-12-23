---
devices: [PKM110]
component: Flatpak's system-wide installs without FUSE
status: workaround-tested
---

# Flatpak installs fail without FUSE: "Could not unmount revokefs-fuse filesystem"

📱 OPPO PKM110 · Android 16 (ColorOS 16), Ubuntu 26.04

- **Symptom:** `flatpak install` downloads an app for the whole system and then fails with `Could not unmount
  revokefs-fuse filesystem at …`.
- **Cause:** Flatpak downloads into a small FUSE file system of its own. Its helper `revokefs-fuse` reports success even
  when it couldn't mount anything. So Flatpak downloads into an ordinary folder, and then can't unmount it.
- **Fix:** in Flatpak: let `revokefs-fuse` return the result of `fuse_main` (not tried).
  - **Workarounds for users:** start Flatpak's system helper with `FLATPAK_DISABLE_REVOKEFS=1`.

## What to do

Flatpak then copies the downloaded files instead. That is its own fallback for systems without `revokefs-fuse`.

**Without systemd,** as in most containers and Linux environments on Android, D-Bus starts the helper. Put a changed
copy of its service file where D-Bus looks first:

```sh
sudo mkdir -p /usr/local/share/dbus-1/system-services
sudo tee /usr/local/share/dbus-1/system-services/org.freedesktop.Flatpak.SystemHelper.service <<'EOF'
[D-BUS Service]
Name=org.freedesktop.Flatpak.SystemHelper
Exec=/usr/bin/env FLATPAK_DISABLE_REVOKEFS=1 /usr/libexec/flatpak-system-helper
User=root
EOF
```

Stop a helper that is still running (`sudo pkill -f flatpak-system-helper`), then install again.

**With systemd,** add the variable to the unit instead (not tested): `sudo systemctl edit
flatpak-system-helper.service`, then

```ini
[Service]
Environment=FLATPAK_DISABLE_REVOKEFS=1
```

Installs with `flatpak install --user` don't use this helper.

This only repairs the install. To run, Flatpak apps need
[namespaces and mounts](../../android/app-sandbox/containers-flatpak-fail-no-namespaces-mount-fuse.md) as well.

## How to check

`ls -l /dev/fuse` fails, or the file can't be opened.

## Tested on

- Ubuntu 26.04 in xp, 15 October 2026, with Flathub's Text Editor and Snapshot installed for the whole system. The
  Flatpak version wasn't noted.
- Containers without `/dev/fuse` weren't tried.
- In Flatpak's main branch on 23 December 2026, `revokefs-fuse` still ignored the result.

## References

- Flatpak: [`revokefs/main.c`](https://github.com/flatpak/flatpak/blob/main/revokefs/main.c), the call of `fuse_main` at
  the end;
  [`flatpak-system-helper.c`](https://github.com/flatpak/flatpak/blob/main/system-helper/flatpak-system-helper.c), which
  reads the variable
