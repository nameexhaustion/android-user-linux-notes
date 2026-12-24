---
devices: [TB710FU]
component: ZUI window blur
status: workaround-tested
---

# Window blur isn't drawn on a Lenovo TB710FU although isCrossWindowBlurEnabled() returns true

▤ Lenovo TB710FU · Android 16 (ZUXOS 1.5) · Snapdragon 8 Gen 3 · Adreno 750

- **Symptom:** a translucent window that asks for a blurred background shows the wallpaper behind it
  perfectly sharp.
- **Cause:** ZUI reports that blur is supported, and Android's compositor accepts the request but doesn't
  draw it. Why is unknown.
- **Fix:** in the app: don't rely on the API on ZUI, and use a more opaque background that
  is readable without blur.

![A maximized translucent terminal over a striped wallpaper. On the left the stripes stay sharp behind the text; on the right they are blurred.](assets/zui-window-blur-device-control.svg)

*Illustration. Left: the TB710FU. Right: the TB336FU, which draws the blur. The wallpaper is invented.*

## What to do

Detect ZUI (the system property `ro.com.zui.version`, or a build ID that contains ZUXOS) and use your
design for devices without blur. xp does this on every ZUI device. The cost is that it also gives up the
blur on the TB336FU, where it works.

## How to check

Put the window over a wallpaper with fine detail and take a screenshot. If the detail stays sharp, blur
isn't drawn. The API can't tell you, nor can the property `ro.surface_flinger.supports_background_blur`.
It is 0 on both tablets, although one blurs.

If the window floats and you see a flat colour instead of the wallpaper, that is a different effect: ZUI
paints an opaque background behind floating windows. An app can only choose its colour.

## Details

The API is on because ZUI adds a switch of its own, `ZuiDynamicBlur`, that counts as well as the property.
SurfaceFlinger listed the blur region on the window's layer, and only the wallpaper was below it. Asking
for blur behind the whole window (`FLAG_BLUR_BEHIND` with `setBlurBehindRadius`) made no difference.
Lenovo's own launcher does show a blurred wallpaper on the same tablet.

Heat, battery saver and the system setting that disables blur were ruled out.

## Tested on

- ▤ Lenovo TB710FU, on 12 November 2026.
- ▤ Lenovo TB336FU, Android 15 (ZUI 17), draws the blur. The two differ in Android version as well as
  model, so this doesn't show which one matters.

**Also searched as:** background blur · setBackgroundBlurRadius
