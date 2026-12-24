---
devices: [PKM110]
component: RealtimeKit (rtkit-daemon) where real-time scheduling is refused
status: workaround-tested
---

# Flatpak apps take 25 seconds to open: RealtimeKit never answers

📱 OPPO PKM110 · Android 16 (ColorOS 16), Ubuntu 26.04

- **Symptom:** the window of a Flatpak app appears only after about 25 seconds, without an error. On Ubuntu,
  `apt install flatpak` brings `rtkit` along.
- **Cause:** the desktop portal, PipeWire and PulseAudio programs ask RealtimeKit for a higher priority. D-Bus starts
  its service, `rtkit-daemon`, which hangs in an Android app. Each program waits until D-Bus gives up, after 25 seconds.
- **Fix:** in the Linux system: remove `rtkit`, or let its start fail at once. Programs carry on without it.

## What to do

Android gives apps no real-time priority, so RealtimeKit has nothing to offer there. Either remove it, after reading
what else apt would remove:

```sh
sudo apt remove rtkit
```

Or, if a package needs it, put a service file that fails at once where D-Bus looks first:

```sh
sudo mkdir -p /usr/local/share/dbus-1/system-services
sudo tee /usr/local/share/dbus-1/system-services/org.freedesktop.RealtimeKit1.service <<'EOF'
[D-BUS Service]
Name=org.freedesktop.RealtimeKit1
Exec=/bin/false
User=root
EOF
```

This works where D-Bus starts services itself. If systemd starts them, use `sudo systemctl mask rtkit-daemon` (not
tested). Then end a hanging daemon: `sudo pkill rtkit-daemon`.

## How to check

```sh
time busctl --system call org.freedesktop.RealtimeKit1 /org/freedesktop/RealtimeKit1 \
  org.freedesktop.DBus.Peer Ping
```

With the fault, this takes 25 seconds. With the fix, it fails at once.

## Details

The daemon was stuck waiting for its "canary", a thread that checks whether real-time programs starve the others. That
the refused priority is what makes it hang is a likely reading. It wasn't traced in the code.

## Tested on

- xp, 15 October 2026. With the second service file, Flathub's Text Editor opened in 5 seconds. Removing the package
  wasn't tried.
- Containers without real-time priority weren't tried.

**Also searched as:** slow start · canary thread
