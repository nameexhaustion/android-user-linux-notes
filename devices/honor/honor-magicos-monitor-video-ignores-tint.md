---
devices: [YLE-W09]
component: MagicOS display hardware and colour transforms on single layers
status: workaround-tested
---

# Video on a monitor keeps its normal colours under a night-light tint on MagicOS

▤ Honor YLE-W09 · Android 16 and 17 (MagicOS) · Snapdragon 8 Gen 5 · Adreno 829, with a USB-C monitor

- **Symptom:** a tool tints the monitor in warm colours, but a video, or a browser in full screen, stays in
  its normal colours.
- **Cause:** the tint is a colour transform on each layer. MagicOS's display hardware accepts such a layer
  and leaves the transform out. Layers that the GPU combines are tinted correctly.
- **Fix:** in the tool that tints: make Android combine the monitor's picture on the GPU.

![A monitor with a warm tint. On the left, the video keeps its blue sky while everything around it is orange. On the right, the video is as warm as the rest.](assets/video-untinted.svg)

*Drawn from measured values: the tint keeps 0.479 of green and 0.205 of blue, as recorded. The desktop and the
video are invented.*

## What to do

This applies to a tool that runs from `adb shell` and sets a colour transform on a mirror of the screen's
layers. Ordinary overlay windows don't use this path.

Add an empty layer on top with a background blur, cropped to one pixel in a corner. Android then combines
every layer below it on the GPU, and the GPU applies the transform. A radius of 10 avoids an extra copy of
the screen for each frame. The device must support background blur (`ro.surface_flinger.supports_background_blur`
is 1).

The cost is that full-screen video and games on the monitor no longer use the display hardware directly while
the tint is on. The extra power wasn't measured.

## How to check

Run `adb shell dumpsys SurfaceFlinger` while the video is untinted. With this fault, the video's layer has the
colour transform and is marked `DEVICE`. Tinted layers are marked `CLIENT`.
[What the two labels mean](../../android/display-and-capture/surfaceflinger-client-composition.md).

## Details

| Monitor mode | Untinted | Transform on the layer | Layers around it |
|---|---|---|---|
| Extend | Chrome in full screen | 0.695 for green | Few, all on the hardware |
| External display only | A YouTube video in a window | 0.479 for green, 0.205 for blue | `CLIENT`, tinted |

The multipliers apply in linear light, so 0.479 turns a green value of 255 into about 184.

In the first case, the hardware composer's own dump showed the page on its own pipe with nothing applying a
matrix. The device sets `ro.vendor.display.skip_color_transform=1`. Whether that is the reason isn't known.

## Tested on

- The night-light helper of xp, in October and November 2026.
- The blur was checked in External display only, where the video's layer changed from `DEVICE` to `CLIENT`.
  It wasn't tried again with an app in full screen in Extend.
- Copy-protected video should stay untinted even with the blur, because the GPU can't read it. That is
  expected from Android's code and wasn't tried.

**Also searched as:** setColorTransform · night light · blue light filter · untinted video · DEVICE composition
