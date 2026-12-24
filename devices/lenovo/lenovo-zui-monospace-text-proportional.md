---
devices: [TB710FU]
component: ZUI's system fonts
status: observed
---

# Terminal text has stretched i and l and squeezed m on Lenovo ZUI

▤ Lenovo TB710FU · Android 16 (ZUI)

- **Symptom:** in a terminal, `i` and `l` are wide bars and `m` is narrow.
- **Cause:** ZUI draws Latin letters of every typeface in its own proportional font, `ZUKChinese.ttf`. That
  includes `Typeface.MONOSPACE`, although `fonts.xml` names Droid Sans Mono for it. A terminal that fits
  each letter to its cell then stretches or squeezes it.
- **Fix:** in the app: load the monospace font from its file, or ship your own. A check on the tablet isn't
  recorded.

![The word mill in four equal terminal cells. On the left i and l are thick bars and m is squeezed. On the right all strokes are alike.](assets/terminal-letters-stretched.svg)

*Illustration. It uses Noto Sans and Noto Sans Mono in place of the tablet's fonts, so the exact widths differ. The right side is the intended look, not a tested result.*

## What to do

```java
Font font = new Font.Builder(new File("/system/fonts/DroidSansMono.ttf")).build();
Typeface mono = new Typeface.CustomFallbackBuilder(
        new FontFamily.Builder(font).build()).build();
```

Read the file name from the `monospace` family in `/system/etc/fonts.xml` instead of fixing it in the
code. Then measure `i` and `m`. If they differ, use a font from your app.

## How to check

```java
Paint p = new Paint();
p.setTypeface(Typeface.MONOSPACE);
p.setTextSize(100);
boolean fixed = p.measureText("i") == p.measureText("m");
```

`false` means that the system has replaced the font.

## Tested on

- xp's terminal, which is based on Termux's. The font was identified by asking Android which file it used
  for monospace text.
- Loading the font from its file was built for this, but a check on the tablet isn't recorded. Other ZUI
  versions weren't checked.

**Also searched as:** terminal font
