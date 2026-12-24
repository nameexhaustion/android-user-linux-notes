---
devices: [TB710FU]
component: Fonts in FEX's x86-64 root filesystem
status: workaround-tested
---

# x86 apps show boxes instead of emoji and Chinese, Japanese or Korean text under FEX

▤ Lenovo TB710FU · Android 16 · Snapdragon 8 Gen 3

- **Symptom:** x86 apps such as Discord draw emoji and many scripts as empty boxes. ARM64 programs on the same system
  show them.
- **Cause:** x86 programs see the fonts folder of the x86 root filesystem, which hides the system's own. It holds only
  what x86 packages brought, here DejaVu and Liberation.
- **Fix:** let the x86 root filesystem's fontconfig read the ARM64 system's fonts through a path that exists only
  there.

![The same chat twice. On the left every emoji and Chinese character is an empty box. On the right they are drawn.](assets/x86-app-emoji-boxes.svg)

*Illustration with an invented chat. The right side shows the intended result, which was not checked in an x86 app's
window.*

## What to do

FEX looks up a path in the x86 root filesystem first and falls back to the real system when it is missing. So a link
with a new name reaches the real fonts, and nothing is copied. With `ROOTFS` set to the folder FEX uses:

```sh
sudo apt install fonts-noto-color-emoji fonts-noto-cjk
sudo mkdir -p /usr/lib/host-fonts
sudo ln -s ../../share/fonts /usr/lib/host-fonts/fonts
sudo tee "$ROOTFS/etc/fonts/conf.d/09-host-fonts.conf" <<'XML'
<?xml version="1.0"?>
<!DOCTYPE fontconfig SYSTEM "urn:fontconfig:fonts.dtd">
<fontconfig>
  <dir>/usr/lib/host-fonts/fonts</dir>
</fontconfig>
XML
```

Don't create `/usr/lib/host-fonts` in the x86 root filesystem. That would hide the link again. Restart the app
afterwards.

For rare symbols, add `fonts-symbola` and `fonts-unifont`. The Chinese, Japanese and Korean fonts take most of the
space: all four packages together need about 130 MB.

## How to check

Run the x86 `fc-list` and `fc-match emoji` under FEX. The first should list far more fonts than before, and the second
should name Noto Color Emoji.

## Tested on

- FEX-2610 in xp, 15 October 2026. The x86 `fc-list` went from 20 to 449 faces and found the emoji font. xp uses its
  own name for the link.
- The window of an x86 app wasn't checked in that test.
- The Chinese, Japanese and Korean package and the two symbol fonts were checked only by asking fontconfig which font
  it would pick.

**Also searched as:** tofu · missing glyphs
