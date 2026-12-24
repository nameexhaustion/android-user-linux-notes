---
devices: [TB522FU]
component: ZUI's wallpaper placement
status: workaround-tested
---

# The wallpaper stays dark behind a see-through app after leaving Desk mode on Lenovo's ZUI

▤ Lenovo TB522FU · Android 16 or 17 (updated from ZUXOS 2.0 to 2.5.10 around the tests)

- **Symptom:** a full-screen app that lets the wallpaper show through, such as a translucent terminal, shows only
  darkness behind it. It happens once Desk mode is turned off, or when you come back from another app.
- **Cause:** after Desk mode, ZUI leaves the wallpaper placed as if Desk mode were still on. Why it is dark after
  a return from another app is unknown.
- **Fix:** in the app: use an opaque background on ZUI, as xp does. None is known that keeps the wallpaper
  visible.
  - **Workarounds for users:** make the window float, then maximize it again.

![A full-screen see-through terminal twice. On the left only darkness lies behind the text. On the right the wallpaper's mountains show through.](assets/zui-dark-wallpaper.svg)

*Illustration. The wallpaper is invented, and the terminal is drawn more see-through than the tested one.*

## What to do

In an app, there is no clean way to keep the wallpaper:

| Tried | After Desk mode | On return from another app |
|---|---|---|
| Dropping `FLAG_SHOW_WALLPAPER` and setting it again | Still dark | Works if it finishes after the return's animation, but what is behind the app flashes |
| Centering the wallpaper with `setWallpaperOffsets` | Still dark | Not tried |

The change back has to wait for `onEnterAnimationComplete`. Made 50 ms after the return, while ZUI's 270 ms
animation was still running, it left the wallpaper hidden. xp now uses an opaque
background on ZUI.

**If your app switches between an opaque and a see-through look,** keep the window's format `TRANSLUCENT` and draw an opaque
background when you want one. In one case after Desk mode the window had been set to `OPAQUE`, and
`setFormat(PixelFormat.TRANSLUCENT)` no longer made it see-through: a flat dark grey showed instead of the wallpaper. Whether
this happens only on ZUI isn't known.

**Workarounds for users:** float the window and maximize it again, with Desk mode off.

## How to check

In `adb shell dumpsys SurfaceFlinger`, look for the wallpaper's layer. It was in the list under the app both when
it showed and when it didn't, so check its position. After Desk mode it was listed as
`{0,-640,3200,3840}` on a screen of 3840 × 2560, so it ended 640 pixels short of the right edge.

If the app's own layer is the lowest one that is drawn, look for the `OPAQUE` format described above.

If the window is floating and you see a flat light grey, that is
[a different ZUI effect](lenovo-zui-translucent-floating-window-shows-grey.md).

## Tested on

- One translucent terminal on one tablet. No other see-through app was tried.
- The stuck `OPAQUE` format was seen once, on ZUXOS 2.0. Keeping the format translucent wasn't tested by itself.
- The wallpaper's position was read after Desk mode only. That the position makes it dark is an inference: a
  shifted wallpaper alone would not explain darkness across the whole window.

**Also searched as:** `zui_ov_desktop_mode` · transparent terminal · desktop mode · black background
