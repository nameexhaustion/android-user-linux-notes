---
devices: [TB336FU]
component: MediaTek H.264 decoder (c2.mtk.avc.decoder)
status: workaround-tested
---

# H.264 video is black in Chrome when MediaTek's decoder is asked for overlay output

▤ Lenovo TB336FU · Android 15 · MediaTek MT6835 · Mali-G57 MC2, driver r38p1

- **Symptom:** H.264 video plays with a black picture. Every frame is lost.
- **Cause:** when overlay usage is requested for its output, the decoder returns MediaTek's own block
  format, `0x7f000001`, which this Mali driver cannot import.
- **Fix:** in the video driver: leave overlay usage out of the output buffers. The decoder then
  returns YV12, and the frames match software decoding.

![In Chrome the same clip is black in the overlay format and visible in the YV12 format.](assets/chrome-mali-overlay-black-video.svg)

*Illustration with an invented scene.*

## What to do

Decide by trying it: decode one small picture into an output surface with overlay usage, import it on
the GPU, and leave overlay usage out if that fails. xp does this once per process with a 64 × 64
H.264 picture, which takes about 0.15 s on this tablet. Do it before the real stream starts, since a
running codec keeps its format on a new surface.

Don't decide from the format number or the driver version alone. 📱 Honor LDY-AN00 cannot import
`0x7f000001` either, but its decoder returns something that works.

## How to check

Look for a failed import with `VK_ERROR_INVALID_EXTERNAL_HANDLE`, and for "unable to sample with
MTK-customized format" in logcat.

## Tested on

- Chrome for Linux on the TB336FU, with the MT6835's H.264 decoder.

**Also searched as:** `COMPOSER_OVERLAY`
