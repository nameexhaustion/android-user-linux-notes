---
devices: [TB336FU]
component: GTK in Flatpak, and the desktop portal's Settings interface
status: workaround-tested
---

# A Flatpak app's window has only a close button, no minimize or maximize

▤ Lenovo TB336FU · Android 15 (ZUI 17)

- **Symptom:** a GTK app from Flatpak, such as Firefox, shows only a close button in its title bar. Other apps on
  the same system have all three buttons.
- **Cause:** the app was started without the address of the D-Bus session bus. A Flatpak app asks the desktop portal
  for the button layout over that bus. Without it, GTK uses its built-in layout, which has only the close button.
- **Fix:** in the script or launcher that starts the app: set `DBUS_SESSION_BUS_ADDRESS`.

![The same window twice. On the left its title bar has only a close button, and a dashed line marks where two are missing. On the right it has minimize, maximize and close.](assets/title-bar-only-close.svg)

*Illustration. The window and the look of the buttons are invented. The dashed line isn't on the screen.*

It was seen with a script that enters the Linux system from outside its desktop session. Starting an app over SSH or in a
chroot can leave the address out in the same way.

## What to do

Start the app with the session's bus address. Where systemd or a similar setup provides the usual socket, it is:

```sh
export DBUS_SESSION_BUS_ADDRESS=unix:path=/run/user/$(id -u)/bus
flatpak run org.mozilla.firefox
```

Run this as the user who owns the session, not as root. The system also needs a portal that answers settings, such as
the package `xdg-desktop-portal-gtk`.

## How to check

Start the app from a terminal. With this fault it printed:

```
Failed to create proxy: Cannot autolaunch D-Bus without X11 $DISPLAY
```

Then ask the portal for the layout, with the same environment:

```sh
gdbus call --session --dest org.freedesktop.portal.Desktop \
  --object-path /org/freedesktop/portal/desktop \
  --method org.freedesktop.portal.Settings.ReadAll "['org.gnome.desktop.wm.preferences']"
```

The answer should contain `'button-layout': <':minimize,maximize,close'>`. If it names only `close`, the bus works and
the setting itself is the reason. Change it:

```sh
gsettings set org.gnome.desktop.wm.preferences button-layout ':minimize,maximize,close'
```

## Tested on

- Firefox from Flatpak in xp on the TB336FU, 14 December 2026. With the bus address and `DISPLAY=:0` set, all three
  buttons appeared. `DISPLAY` wasn't tested on its own.
- Only Flatpak was tried. A GTK app in a plain chroot or another sandbox wasn't.

**Also searched as:** no minimize button · no maximize button · missing title bar buttons · gtk-decoration-layout
