---
devices: [TB710FU]
component: fontconfig's defaults on Ubuntu, subpixel text on rotating or unknown screens
status: workaround-tested
---

# Text has coloured fringes in Linux apps on a tablet or its monitor

▤ Lenovo TB710FU · Android 16, Ubuntu 26.04

- **Symptom:** letters in Chrome and other Linux apps have red and blue edges and look blurry. In Firefox, text may
  also look narrower than in Chrome or VS Code.
- **Cause:** Ubuntu's fontconfig settings turn on subpixel text for red, green and blue stripes from left to right.
  That is wrong once a tablet turns, and on a monitor with another order.
- **Fix:** set grey smoothing and slight hinting in fontconfig, for one user or for the whole system.

## What to do

Save this as `/etc/fonts/conf.d/09-grey-text.conf`:

```xml
<?xml version="1.0"?>
<!DOCTYPE fontconfig SYSTEM "urn:fontconfig:fonts.dtd">
<fontconfig>
  <match target="pattern">
    <edit name="rgba" mode="append"><const>none</const></edit>
    <edit name="hintstyle" mode="append"><const>hintslight</const></edit>
  </match>
</fontconfig>
```

The number matters. The first file to set a value wins here, and Ubuntu's `10-sub-pixel-rgb.conf` comes at 10. A
user's own `fonts.conf` can still choose something else. Restart the apps afterwards.

**Why slight hinting?** Firefox applies the setting at every scale. Chrome and Electron ignore it when the screen's
scale is above 1. With full hinting, Firefox therefore drew the same font narrower and squarer than VS Code beside it.

## How to check

```sh
fc-match -v sans-serif | grep -E 'rgba|hintstyle'
```

The first number should be 5 for `rgba` (none) and 1 for `hintstyle` (slight).

## Tested on

- Chrome on a 1920 × 1080 monitor connected to a tablet, 6 October 2026: coloured fringes with Ubuntu's defaults. xp's
  Ubuntu images have shipped this setting since.
- Slight hinting was chosen on the TB710FU at a scale of 2.5, 17 October 2026, by comparing Firefox with VS Code. On a
  monitor at scale 1, text is a little softer than with full hinting.

**Also searched as:** ClearType · blurry text
