---
component: "GTK 3, gtk-application-prefer-dark-theme in settings.ini"
status: observed
---

# The file picker stays dark after you switch the desktop to the light theme

GTK 3 · seen in an Electron app whose picker is drawn by xdg-desktop-portal-gtk

- **Symptom:** the app itself turns light, but its Open and Save windows stay dark.
- **Cause:** another process draws the picker, and it was started while the desktop was dark. It read
  `gtk-application-prefer-dark-theme=true` from `settings.ini` then, and GTK 3 doesn't read that file again.
- **Fix:** in the desktop's or shell's theme switch: leave that key out, or keep it `false`, and choose the dark theme
  by its name, `Adwaita-dark`. GTK follows a change of name while it runs. Not tested on a device.
  - **Workarounds for users:** restart the picker's process: `systemctl --user restart xdg-desktop-portal-gtk`, or end it where
    there is no systemd. Not tried.

![A light editor window with its Open file window in front, twice. On the left the Open file window is dark. On the right it is light like the editor.](assets/file-picker-stays-dark.svg)

*Illustration. The app, the folders and the shades are invented.*

## What to do

To switch to dark:

```sh
gsettings set org.gnome.desktop.interface gtk-theme Adwaita-dark
gsettings set org.gnome.desktop.interface color-scheme prefer-dark
```

To switch to light, set `Adwaita` and `default`. The second key is for newer programs, such as those with libadwaita,
Firefox and Chrome.

Then remove `gtk-application-prefer-dark-theme` from `~/.config/gtk-3.0/settings.ini` and
`~/.config/gtk-4.0/settings.ini`. An older version of your tool may have left it at `true`.

## How to check

```sh
grep prefer-dark ~/.config/gtk-*/settings.ini
```

If it says `true` or `1` while the desktop is light, or did so when the picker's process started, this is the cause.

## Tested on

- Seen in xp on 2 November 2026. The cause was found by reading the code.

## See also

- [Obsidian from Flatpak stays light](../apps/obsidian-flatpak-stays-light-adwaita-dark-missing.md)
- [Chrome 156 is one switch behind](../apps/chrome-156-light-dark-switch-one-step-late.md)

**Also searched as:** file chooser
