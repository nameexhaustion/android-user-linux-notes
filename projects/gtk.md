[Field guide](../README.md) / [Projects](README.md)

# GTK, GLib and Qt: known faults

Desktop programs on xp's Wayland compositor. xp carries no patch for it.

## Met in GTK and GLib programs

| Symptom | Devices | Fix |
|---|---|---|
| [A Flatpak app's window has only a close button](../linux/x11-and-wayland/gtk-flatpak-window-only-close-button.md) | TB336FU | In the script or launcher: set `DBUS_SESSION_BUS_ADDRESS` |
| [GTK3 apps ignore the compositor's keymap](../linux/x11-and-wayland/gtk3-ignores-compositor-keymap-before-linux-6-7.md) | CPH2343 | In the compositor: seal only the keymap's size. **Workarounds for users:** use Linux 6.7 or later |
| ["Failed to close file descriptor for child process"](../android/app-sandbox/close-range-einval-glib-cannot-start-programs.md) | CPH2343 | In the host app: turn `EINVAL` into `ENOSYS` |
| [A GTK dialog is a dot or much too tall](../linux/x11-and-wayland/gtk-dialog-tiny-or-too-tall-first-configure.md) | Not recorded | In the compositor: send 0×0 first, and decide at the first buffer |
| [A compositor uses a whole CPU core while a GTK 3 app is open](../linux/x11-and-wayland/gtk3-busy-loop-kde-decoration-request.md) | Not recorded | In the compositor: don't answer a request for a mode you refuse |
| [Qt dialogs have no title bar or close button](../linux/x11-and-wayland/qt-dialog-without-title-bar-xdg-decoration.md) | Not recorded | In the compositor: answer client-side decorations for dialogs |
| [LibreOffice's "Document in Use" dialog is hidden behind an empty start window](../linux/x11-and-wayland/libreoffice-document-in-use-dialog-hidden.md) | PKM110 | In the compositor: move the dialog onto the window that appears after it |
| [Text copied in a GTK 3 app is lost ("Broken pipe")](../linux/x11-and-wayland/gtk3-copied-text-lost-broken-pipe.md) | Not recorded | In the compositor or clipboard bridge: keep the running read if the source is the same |
| [An Electron app looks frozen and its file chooser is a separate window](../linux/x11-and-wayland/file-chooser-opens-as-separate-window-xdg-foreign.md) | Not recorded | In the compositor: implement xdg-foreign v1 and v2. **Workarounds for users:** find the chooser and close it |
| [The file picker stays dark after a switch to light](../linux/x11-and-wayland/gtk-file-picker-stays-dark-after-switch-to-light.md) | Not recorded | In the theme switch: name the dark theme, don't set GTK's dark preference (not tested). **Workarounds for users:** restart the picker's process (not tried) |
