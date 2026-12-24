---
devices: [TB710FU]
component: SurfaceFlinger, layers placed with a destination frame
status: workaround-tested
---

# Chrome's text looks blurry on an external monitor while Firefox is sharp

▤ Lenovo TB710FU · Android 16 · Adreno 750, with an HDMI monitor

- **Symptom:** all text in one app's window is a little soft, while other apps are sharp. Here it was Chrome for
  Linux, on an HDMI monitor. Any window whose buffer is larger than the part shown can have it.
- **Cause:** the window showed 960 × 914 pixels of a 1280 × 1280 buffer. With a destination frame, Android
  scales the whole buffer and then scales the crop back. That leaves the picture a fraction of a pixel
  off, so every pixel is mixed with its neighbours.
- **Fix:** in the app: place unscaled layers with a position and a crop, not with a destination frame.

![Magnified pixels. With a destination frame a black and white checkerboard is almost flat grey and a word is soft. With a position and a crop every pixel is sharp.](assets/destination-frame-blur.svg)

*Drawn from measured values: the checkerboard's contrast rises from 2 to 85 of 255 on the left and is 255 on the right. The word is invented and went through the same calculated filter.*

## What to do

With the NDK, for a layer shown at its own size:

1. Call `ASurfaceTransaction_setGeometry` with empty source and destination rectangles, which clears an
   earlier destination frame. Its last argument also sets the buffer's transform, so pass the one you
   need, not 0.
2. Call `ASurfaceTransaction_setPosition` and `ASurfaceTransaction_setCrop`, with the crop in buffer
   pixels.

Keep the destination frame for layers that really are scaled. Also cut a layer at the edge of its window
yourself. When Android cut it, the crop ended on a fraction of a pixel.

## How to check

Show a pattern of alternating black and white pixels. If it arrives as flat grey, the layer is being
filtered.

In `adb shell dumpsys SurfaceFlinger`, compare the layer's `sourceCrop` with its `displayFrame`. They
should be whole pixels and equal in size. This is necessary but not enough: the second fault below had a
clean crop and was still blurred.

## Details

| State | `sourceCrop` for a 950 × 914 window | Checkerboard contrast, of 255 |
|---|---|---:|
| Android cuts the shadow at the window's edge | 949.7 × 914.2 | not measured |
| The app cuts it, destination frame kept | 950 × 914 | 2–85 |
| Position and crop | 950 × 914 | 255 |

Chrome's own picture was sharp in every case, which its DevTools screenshot showed. The blur was added
after Chrome.

## Tested on

- Chrome for Linux in xp, which shows Linux windows as SurfaceControl layers. The faulty
  layers were drawn by the GPU, not by the display hardware.

**Also searched as:** setPosition · setCrop · setDestinationFrame · blurry text · `wp_viewport`
