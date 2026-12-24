---
devices: [TB522FU]
component: Chromium 150 in Electron 43, with a Flatpak runtime that lacks Adwaita-dark
status: workaround-tested
---

# Obsidian from Flathub stays light after the system switches back to dark

▤ Lenovo TB522FU · Android 17 (ZUXOS 2.5)

- **Symptom:** the system goes from light to dark, but an open Obsidian window stays light.
- **Cause:** Electron reads dark mode from two places. The desktop portal says dark, but the GTK theme overrides it: the
  Flatpak runtime has no `Adwaita-dark`, so GTK falls back to a light background.
- **Fix:** in Chromium: a later version [gives the portal's preference
  priority](https://chromium.googlesource.com/chromium/src/+/2c9938b8f5b5a46b0a69da85062bca897d9c01ea), so a newer
  Electron may be enough. None was tested.
  - **Workarounds for users:** give Flatpak apps the `Adwaita-dark` theme, then restart Obsidian.

![A dark desktop with a notes window, twice. On the left the window is still white. On the right it is dark like the rest.](assets/app-stays-light-in-dark-mode.svg)

*Illustration with an invented notes app and desktop.*

## What to do

Install the theme from Flathub:

```sh
flatpak install flathub org.gtk.Gtk3theme.Adwaita-dark
```

Or copy one file for Obsidian only. On Ubuntu it comes from the package `gnome-themes-extra-data`:

```sh
mkdir -p ~/.var/app/md.obsidian.Obsidian/data/themes/Adwaita-dark/gtk-3.0
cp /usr/share/themes/Adwaita-dark/gtk-3.0/gtk.css \
   ~/.var/app/md.obsidian.Obsidian/data/themes/Adwaita-dark/gtk-3.0/
```

Or give it to every GTK 3 Flatpak without a download, for example on a system image. As root, create
`/var/lib/flatpak/extension/org.gtk.Gtk3theme.Adwaita-dark/<arch>/3.22/gtk.css`, with `aarch64` or `x86_64` for `<arch>`, holding one
line:

```css
@import url("resource:///org/gtk/libgtk/theme/Adwaita/gtk-contained-dark.css");
```

It uses the dark theme built into GTK 3. Don't replace a file that is already there. If you later install the theme from Flathub,
Flatpak uses that one.

Obsidian's own theme setting must be the default, which follows the system. The option `--ui-toolkit=fallback` didn't help.

## How to check

`gsettings get org.gnome.desktop.interface gtk-theme` can say `Adwaita-dark` although the theme is missing inside the
sandbox. Look there instead:

```sh
flatpak run --command=ls md.obsidian.Obsidian /usr/share/runtime/share/themes
```

Then switch the system to light and back to dark.

## Details

Three copies of Obsidian's Electron went through the same switch from dark to light and back:

| Copy | GTK background after returning to dark | Electron and its page |
|---|---|---|
| Unchanged | Light | Light |
| With `Adwaita-dark` | Dark | Dark |
| Unchanged, with `--ui-toolkit=fallback` | Not measured | Light |

The portal delivered the change each time. It is defined by the
[Settings interface](https://flatpak.github.io/xdg-desktop-portal/docs/doc-org.freedesktop.portal.Settings.html). This
version of Chromium works out the toolkit's theme from its background colour, and that answer can replace the portal's.
GTK finds themes [by name in its data folders](https://docs.gtk.org/gtk3/class.CssProvider.html).

## Tested on

- Obsidian 1.15.1 (Electron 43.8.9, Chromium 150.0.7871.250) with the Freedesktop 26.08 runtime and Flatpak 1.16.6, in
  Ubuntu on the TB522FU.
- The copied file, and a shared theme in Flatpak's extension folder, both made Electron follow each switch in test
  profiles. The Flathub package itself was not installed in these tests.

**Also searched as:** prefers-color-scheme · nativeTheme · color-scheme
