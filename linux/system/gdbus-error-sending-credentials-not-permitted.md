---
devices: [CPH2343]
component: GLib's D-Bus client under a layer that changes user IDs
status: workaround-tested
---

# "Error sending credentials: Error sending message: Operation not permitted": GTK programs can't reach D-Bus

📱 OPPO CPH2343 · Android 13 (ColorOS 13)

- **Symptom:** Xfce programs print `Failed to initialize Xfconf: Error sending credentials: Error sending message:
  Operation not permitted`. Other GLib programs, such as those that use dconf, can't connect either. Programs that use
  the older library `libdbus` can.
- **Cause:** the Linux programs run under a layer that tells them another user ID than their real one. GLib sends that
  ID to the bus in a message the kernel checks, and the kernel refuses an ID that isn't the sender's.
- **Fix:** in the layer that changes the IDs: put the real IDs into outgoing `SCM_CREDENTIALS` messages, and translate
  them back for the receiver.

## What to do

An app on Android has one user ID, such as 10234. Layers that run Linux programs often show them 1000 or 0 instead,
by changing what `getuid()` returns. For D-Bus they need to change these as well:

| Call | Change |
|---|---|
| `sendmsg` with `SCM_CREDENTIALS` | the invented user and group become the real ones |
| `recvmsg` with `SCM_CREDENTIALS` | the real ones become the invented ones of the sender |
| `getsockopt` with `SO_PEERCRED` or `SO_PEERGROUPS` | the same for the peer |

If programs can have different invented IDs, look the sender's up by its process number. A real ID is the same for all
of them.

User namespaces don't have this problem. The kernel translates the IDs itself.

## How to check

```sh
dbus-run-session -- gdbus call --session --dest org.freedesktop.DBus \
  --object-path /org/freedesktop/DBus --method org.freedesktop.DBus.GetId
```

With this fault, it prints the error. `dbus-send` uses `libdbus`, so it isn't a test.

## Tested on

- xfce4-terminal in xp, 29 September 2026. After the change, `xfconf-query` could read and write settings on the phone.
  `gdbus call` was checked on a computer.
- `proot` with `-0` or `-i` also invents IDs. Whether it handles this wasn't tested.

## References

- GLib: [`g_unix_connection_send_credentials`](https://gitlab.gnome.org/GNOME/glib/-/blob/main/gio/gunixconnection.c)
- Linux: [`scm_check_creds`](https://github.com/torvalds/linux/blob/master/net/core/scm.c) returns `EPERM`

**Also searched as:** fake root
