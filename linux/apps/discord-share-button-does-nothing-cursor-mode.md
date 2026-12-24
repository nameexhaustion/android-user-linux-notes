---
devices: [TB710FU]
component: Desktop portal backends, the ScreenCast interface's cursor modes
status: workaround-tested
---

# Discord's screen share button does nothing: "Unavailable cursor mode 2"

▤ Lenovo TB710FU · Android 16, Ubuntu 26.04

- **Symptom:** in Discord for Linux, choosing what to share does nothing. The portal's log says "Unavailable cursor
  mode 2".
- **Cause:** Discord asks the desktop portal for only one way to show the pointer, drawn into the picture (mode 2,
  "embedded"). If the desktop's portal backend doesn't offer that, `xdg-desktop-portal` refuses the request.
- **Fix:** in the portal backend: include 2 in `AvailableCursorModes`, and draw the pointer into the frames when it is
  asked for.

## What to do

`AvailableCursorModes` is a sum of flags:

| Flag | Pointer |
|---|---|
| 1 | Hidden |
| 2 | Embedded in the picture |
| 4 | Sent separately, as metadata |

Offer at least 3. In `SelectSources`, read `cursor_mode` and use 1 if it is missing.

If your backend can't draw the pointer, offering 2 still lets Discord share, but viewers won't see the pointer.

## How to check

```sh
busctl --user get-property org.freedesktop.portal.Desktop \
  /org/freedesktop/portal/desktop org.freedesktop.portal.ScreenCast AvailableCursorModes
```

`u 1` means that only the hidden pointer is offered, and Discord's share fails. `u 3` and `u 7` are fine.

## Tested on

- x86 Discord 1.0.161 under the FEX emulator, with xp's own portal backend, 15 October 2026. The share worked after
  this change and two others: [PipeWire's modules](../fex-and-wine/fex-x86-apps-missing-egl-pipewire-alsa-packages.md)
  and a fix in a graphics driver.
- The backends of GNOME, KDE and wlroots were not tested.

## References

[The ScreenCast portal](https://flatpak.github.io/xdg-desktop-portal/docs/doc-org.freedesktop.portal.ScreenCast.html)

**Also searched as:** Go Live
