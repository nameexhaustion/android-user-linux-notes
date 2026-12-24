---
devices: [TB522FU, SM-S731B, SM-X610]
component: window captions in ZUI and Samsung DeX
status: workaround-tested
---

# A window's caption turns black when an app makes it transparent on Lenovo's ZUI or Samsung DeX

▤ Lenovo TB522FU · Android 16 (ZUXOS 2.0)<br>
📱 Samsung SM-S731B · Android 17 (One UI 9), DeX on a monitor<br>
▤ Samsung SM-X610 · Android 16 (One UI 8.5), DeX on its own screen

- **Symptom:** the strip at the top of a floating window is solid black, although the app asked for a
  transparent caption so that its own colour would show there.
- **Cause:** two different ones. DeX paints the caption black itself. ZUI leaves it transparent, but
  starts the app's content below it, so the window's black background shows.
- **Fix:** in the app: on DeX, don't ask for a transparent caption. On ZUI, colour the window from its top edge
  (not tried on the tablet).

![On ZUI, a black strip lies above the app's coloured top bar. As intended, the colour reaches the window's top edge.](assets/zui-caption-black-strip.svg)

*Illustration with an invented app. The right side shows the intended colour, which was not checked on the tablet.*

![On DeX, the caption is black while transparency is requested and almost white once the request is cleared.](assets/dex-caption-black.svg)

*Illustration with an invented app. The light caption has the measured daytime colour.*

## What to do

The request is `APPEARANCE_TRANSPARENT_CAPTION_BAR_BACKGROUND`. Find out which cause you have:

| | Lenovo ZUI | Samsung DeX |
|---|---|---|
| Who paints the black | Your window's background | The system |
| Without the request | Not recorded | An opaque caption, light by day and dark at night |
| What to do | Keep the request, and colour the window behind the caption | Clear the request |

**On ZUI,** set the window's background, or a layer behind the content, to the colour of your top bar.
Don't size that layer from the insets. The top inset is zero here, so it would get no height.

**On DeX,** clear the request while the window is in DeX. Outside DeX the results differ: on the SM-X610, one
floating window showed its colour through the caption, and another had a black strip there
([see below](#floating-windows-outside-dex)). To detect DeX:

- **On a monitor:** the display's description contains `FLAG_EXTERNAL_DEX_HOSTING`.
- **On the device's own screen:** `WindowInsets.getBoundingRects(captionBar())` (API 35) isn't empty.

Those rectangles exist only while you request the transparent caption. Decide once and remember the answer,
or the caption flips back and forth. Decide again when the window is shown after being hidden, or when its
density, night mode, screen or multi-window state changes, but not on every resize.

You can't choose the DeX caption's colour. A `TaskDescription` colour, status bar colours,
`APPEARANCE_LIGHT_CAPTION_BARS` and the window background changed nothing. A dark app therefore keeps a light
caption by day.

## How to check

- **ZUI:** run `adb shell dumpsys activity <package>/<activity>` and find the view hierarchy. The first
  `LinearLayout` inside the `DecorView` starts at `0,98` instead of `0,0`.
- **DeX:** set and clear the request in the same window. `adb shell dumpsys display` shows the monitor's flags.

## Details

On the TB522FU the content started 98 pixels down, the height of the caption, although the app had called
`setDecorFitsSystemWindows(false)`. In DeX the opaque caption was RGB (252, 252, 255) by day and (45, 45, 48)
at night.

### Floating windows outside DeX

Two checks on the SM-X610, two days apart, disagree:

- **2 December 2026:** a window that had stayed open while DeX was turned off showed a transparent caption
  again.
- **4 December 2026:** the top 38 pixels of an ordinary One UI floating window were black. The app's own colour
  did reach under the caption, so something above it drew the black. The system's window-sized `Freeform
  Outline` layer is suspected, but it wasn't isolated.

What made the difference isn't known.

## Tested on

- ZUI: seen in one app on the TB522FU. The change was built but not tried on the tablet. On the TB336FU with
  Android 15 the inset arrives, and the strip doesn't appear.
- DeX: the opaque caption was confirmed on both Samsung devices, and through six resizes on the SM-X610.
- A floating window on the SM-S731B's own screen was not checked.

**Also searched as:** caption bar · edge to edge · black title bar
