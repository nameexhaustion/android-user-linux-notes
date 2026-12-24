---
devices: [TB522FU]
component: Android TextView with icons in shortened text
status: observed
---

# A dotted box with "OBJ" appears at the end of a shortened line of text in an Android app

▤ Lenovo TB522FU · ZUXOS 2.5

- **Symptom:** a line of text with small icons in it is too long for its space. Where it is cut, a dotted
  box with the letters OBJ appears.
- **Cause:** probably the way Android shortens text that contains icons. The box is how a font draws U+FFFC,
  the placeholder for an embedded object. This was not confirmed in Android's source.
- **Fix:** in the app: shorten such a line yourself, and never cut inside an icon. That this removes the box
  wasn't checked on the tablet. The box is harmless.

![The same status line twice, with icons and a highlighted word. Cut by Android, it ends in a dotted box with the letters OBJ. Cut by the app, it ends in three dots.](assets/obj-box-in-ellipsized-text.svg)

*Illustration. The words and icons are invented.*

## What to do

The affected line used `ReplacementSpan`s, for icons and for a highlighted background, together with
`TextUtils.TruncateAt.END`.

1. Turn `setEllipsize` off for that line.
2. Measure the parts, and add whole groups of icon and text while they fit.
3. Put a plain "…" after the last one.
4. Do it again when the width or the text changes.

`ImageSpan` is a `ReplacementSpan` too.

## How to check

Give the line an end ellipsis and make it narrower step by step, so that the cut falls on an icon. If the box
appears only at some widths, this is the likely cause. If it is there at every width, look for a U+FFFC in the
text itself.

## Details

Android appears to put U+FFFC in the place of each `ReplacementSpan` while it measures and shortens a line. A
cut inside such a range could then leave the bare placeholder to be drawn.

## Tested on

- Seen once, in the system monitor of xp.
- The replacement passed its tests off the device. That it removes the box was not checked on the tablet.

**Also searched as:** object replacement character · ellipsize
