---
component: Wayland compositors with KDE's server decoration protocol, and GTK 3
status: observed
---

# A compositor uses a whole CPU core while a GTK 3 app such as Firefox is open

GTK 3 on Wayland, with `org_kde_kwin_server_decoration` · seen with Firefox, device not recorded

- **Symptom:** while a GTK 3 window is open, the app and the compositor exchange about 10,000 requests and answers a second, even
  when nothing happens. That costs about one CPU core.
- **Cause:** GTK 3 draws its own title bar and asks for client-side decorations. If the compositor answers
  "server-side", GTK asks again at once, and the two never stop.
- **Fix:** in the compositor: don't answer a request for a mode you refuse.

## What to do

This applies to compositors that offer `org_kde_kwin_server_decoration` and insist on server-side decorations.

1. Send the `mode` event once when the decoration object is created.
2. On `request_mode`, send `mode` only if the client asks for the mode already in use.
3. If it asks for another mode, send nothing. The mode from step 1 stays in force.

Granting the client's request, as the protocol expects, ends the exchange too.

The newer protocol, `zxdg_toplevel_decoration_v1`, has other rules. xp still answers every request there.

## How to check

Run `WAYLAND_DEBUG=1 firefox` and leave the window alone. The fault is there if `request_mode` and `mode` lines for
`org_kde_kwin_server_decoration` keep scrolling past.

## Details

GTK 3 repeats its request whenever a `mode` event differs from what it wants (`kwin_server_decoration_mode_set` in
`gdkwindow-wayland.c`). The protocol allows that: "the client can again request a different mode. It's the responsibility
of the server to prevent a feedback loop." So the fix belongs in the compositor.

## Tested on

- Firefox in xp's compositor, 30 September 2026. The device and the Firefox version weren't recorded.
- A test client checks that a refused request gets no answer. The message rate and CPU use after the change aren't in the
  record.
- GTK 4 and other GTK 3 programs weren't tested.

## References

- KDE: [the protocol](https://invent.kde.org/libraries/plasma-wayland-protocols/-/blob/master/src/protocols/server-decoration.xml),
  with the sentences quoted above.
- GTK: [`gdkwindow-wayland.c`](https://gitlab.gnome.org/GNOME/gtk/-/blob/gtk-3-24/gdk/wayland/gdkwindow-wayland.c) in the
  3.24 branch, read on 24 December 2026.

**Also searched as:** busy loop · `100% CPU`
