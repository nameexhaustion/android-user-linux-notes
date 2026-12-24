---
devices: [PKM110]
component: systemd's user manager without logind
status: workaround-tested
---

# `systemctl --user` doesn't work, or sockets disappear, when systemd runs without logind

📱 OPPO PKM110 · Android 16 (ColorOS 16), systemd 259

- **Symptom:** systemd runs in a container or an app without logind, and the user manager stops with "Trying to run as
  user instance, but $XDG_RUNTIME_DIR is not set". Once it starts, the desktop's PipeWire socket is gone, or
  `systemd-run --user` fails with "Failed to connect to user scope bus".
- **Cause:** logind normally prepares the user's folder in `/run/user` before the desktop starts. Here the desktop was
  there first, and systemd's units set up the same places again.
- **Fix:** in the container's or app's units: set the variable, keep systemd from mounting over the folder, mask the
  sockets that something else already serves, and connect the manager to the existing session bus.

## What to do

This is for people who add systemd to a session that already has its own bus and sound server.

**1. Give the manager its folder.** In `/etc/systemd/system/user@.service.d/runtime-dir.conf`:

```ini
[Service]
Environment=XDG_RUNTIME_DIR=/run/user/%i
```

**2. Keep the folder's contents.** `user-runtime-dir@.service` mounts an empty file system over `/run/user/<number>`,
which hides the sockets in it. Turn its commands into no-ops, in
`/etc/systemd/system/user-runtime-dir@.service.d/keep.conf`:

```ini
[Service]
ExecStart=
ExecStart=/bin/true
ExecStop=
ExecStop=/bin/true
```

Don't skip the unit with a condition. `user@.service` is bound to it and then fails too.

**3. Mask what is already served.** A socket unit replaces a socket file that another program is listening on. Before
the first start:

```sh
systemctl --global mask pipewire.socket pipewire-pulse.socket podman.socket
```

Mask only those that something outside systemd provides.

**4. Connect to the existing session bus.** The manager connects when its `dbus.socket` is active and `dbus.service`
is running. If the bus is started elsewhere, give it placeholders in `/etc/systemd/user/`, so that the real `bus` file
isn't touched:

```ini
# dbus.socket
[Socket]
ListenStream=%t/bus-placeholder

# dbus.service (a separate file)
[Unit]
Requires=dbus.socket
After=dbus.socket
[Service]
ExecStart=/usr/bin/sleep infinity
```

A service of `Type=oneshot` with `RemainAfterExit=` isn't enough. It counts as active, but not as running.

**5. After each start of the bus,** in this order, with the display's variables filled in:

```sh
systemctl --user restart dbus.service
until busctl --user --acquired list | grep -q '^org\.freedesktop\.systemd1 '; do sleep 0.1; done
dbus-update-activation-environment --systemd WAYLAND_DISPLAY DISPLAY XDG_CURRENT_DESKTOP
```

- Without the restart, the manager never reconnects to a new bus.
- Without the wait, the bus tries to start a second systemd, which exits with an error. Add a time limit in a real
  script.

## How to check

- `systemctl --user is-system-running` prints `running` or `degraded`.
- `systemd-run --user --wait true` returns at once.
- `ls -l $XDG_RUNTIME_DIR` still shows the sockets that were there before.

## Tested on

- systemd 259 in Ubuntu 26.04 in xp, 12 November 2026, with units of the same content written by a generator. With
  them `systemd-run --user --wait true` took 20–36 ms, and the manager reconnected after the bus came back.
- A socket unit replacing a live socket file was tried on a spare path for Podman, and seen with PipeWire's own path
  while no server was running.
- The files above are a shortened form and weren't run as they stand. An ordinary container was not tested.

**Also searched as:** `pam_systemd` · org.freedesktop.systemd1
