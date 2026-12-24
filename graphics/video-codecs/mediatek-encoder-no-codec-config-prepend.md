---
devices: [PKM110]
component: MediaTek video encoder (c2.mtk) with KEY_PREPEND_HEADER_TO_SYNC_FRAMES
status: reproduced
---

# MediaTek's encoder never sends the codec configuration when headers are added to key frames

📱 OPPO PKM110 · Android 16 (ColorOS 16) · Dimensity 8350

- **Symptom:** an app waits for the encoder's `BUFFER_FLAG_CODEC_CONFIG` buffer and never gets one. It can't write its
  MP4 header or start its stream.
- **Cause:** the app also asked for headers in front of every key frame (`prepend-sps-pps-to-idr-frames`). MediaTek's
  encoder then leaves the separate buffer out. Qualcomm's sends both.
- **Fix:** in the app: leave that key out, keep the configuration buffer, and put its bytes in front of each key frame
  yourself.

## What to do

1. Don't set `MediaFormat.KEY_PREPEND_HEADER_TO_SYNC_FRAMES` (`prepend-sps-pps-to-idr-frames`).
2. When a buffer has `BUFFER_FLAG_CODEC_CONFIG`, copy it and don't send it as a frame. Replace your copy if another
   one comes.
3. For each output with `BUFFER_FLAG_KEY_FRAME`, send the copy first and the frame after it. The result is a normal
   Annex B stream.

If you keep the key, be ready for both: take the headers from the first key frame when no configuration buffer has
come before it.

| `prepend-sps-pps-to-idr-frames` | MediaTek | Qualcomm |
|---|---|---|
| Not set | A configuration buffer; key frames without headers | The same |
| 1 | No configuration buffer; every key frame has headers | A configuration buffer, and every key frame has headers |

## Tested on

- `c2.mtk` H.264 and HEVC encoders on the PKM110, and `c2.qti` ones on a Snapdragon 8 Gen 3 tablet, with a small NDK
  program on 1 October
  2026. Other chips were not tested.

## See also

[MediaTek's encoder stalls with `operating-rate`](mediatek-encoder-stalls-operating-rate.md)

**Also searched as:** csd-0 · MediaMuxer
