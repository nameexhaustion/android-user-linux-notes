---
component: Chrome's camera capture on Linux (V4L2) with full-range YUV
status: observed
---

# A virtual webcam looks too dark in Chrome on Linux: dark areas turn black and bright ones white

Linux · seen with cameras passed on from Android

- **Symptom:** a camera picture from a virtual webcam loses its shadows and highlights in Chrome. The background of a
  dim room turns black.
- **Cause:** Chrome reads YUV frames from a V4L2 camera as limited range (luma 16–235). The device sent full range
  (0–255). Chrome ignores the field that says so.
- **Fix:** in the program that feeds the virtual webcam: convert to limited range, and declare it.

![A person in a dim room, twice. On the left the wall is almost black and the shelf and books behind the person can hardly be seen. On the right they can.](assets/webcam-dark-areas-black.svg)

*Illustration with an invented room. The change in brightness is drawn about twice as strong as it is, so that it
shows at this size.*

## What to do

This applies to programs that write to `v4l2loopback` and to other bridges. Android's cameras deliver full range, so a
bridge from Android always has to convert.

For 8-bit samples:

```
Y' = 16 + Y × 219 / 255
U' = 128 + (U − 128) × 224 / 255      the same for V
```

Then set these in `struct v4l2_pix_format`, so that programs that do read them agree:

| Field | Value |
|---|---|
| `quantization` | `V4L2_QUANTIZATION_LIM_RANGE` |
| `ycbcr_enc` | `V4L2_YCBCR_ENC_601` |
| `colorspace` | `V4L2_COLORSPACE_SRGB` |

Ordinary USB webcams send limited range, so programs are used to it. With FFmpeg, the filter `scale=out_range=limited`
should do the conversion (not tested here).

## How to check

Send a grey ramp from 0 to 255 through the webcam. With the fault, the steps below 16 all look black and those above
235 all look white in Chrome.

`v4l2-ctl -d /dev/video0 --get-fmt-video` shows the declared range. A right declaration alone doesn't fix the picture
in Chrome.

If the whole picture is dark but no detail is cut off, the camera's [frame-rate
setting](../../android/video/camera-picture-dark-fixed-frame-rate-range.md) is the more likely cause.

## Tested on

- xp's bridge from Android's cameras to V4L2, 19 October 2026. The loss was seen in Chrome in a dim room, and the
  bridge has converted the frames since.
- The device, Chrome's version and a comparison after the change weren't recorded. Current Chrome was not checked.
  `v4l2loopback` was not tested.

**Also searched as:** crushed blacks · getUserMedia · webcam too dark
