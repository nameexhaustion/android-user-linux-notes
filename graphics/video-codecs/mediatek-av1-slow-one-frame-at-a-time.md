---
devices: [PKM110]
component: MediaTek AV1 decoder (c2.mtk.av1.decoder) fed one frame at a time
status: timing-tested
---

# AV1 hardware decoding in FFmpeg or Firefox is slower than software on a MediaTek phone

📱 OPPO PKM110 · Android 16 (ColorOS 16) · Dimensity 8350

- **Symptom:** FFmpeg decodes a 4K AV1 clip in hardware at 18 frames per second. Software decoding on the same phone
  reaches 34. Chrome plays such video in hardware without this limit.
- **Cause:** FFmpeg waits for each frame before it sends the next one. This decoder needs about 60 to 70 ms for a 4K
  frame, and is fast only when several are on their way at once.
- **Fix:** in the player: send further frames without waiting for each result. If that isn't possible, set
  `operating-rate` to 120, which saves about 15%.

## What to do

- **Feed ahead.** The same decoder handled 4K at 60 frames per second when frames were sent ahead.
- **Set `operating-rate`** for `c2.mtk.` decoders if your design must wait for each frame, as VA-API drivers under
  FFmpeg do. Don't set it for [MediaTek's encoders](mediatek-encoder-stalls-operating-rate.md). They stall.
- **Don't take the delay for a held frame.** The decoder keeps nothing back. A driver that sends the last data again
  after 40 ms of silence, to push a frame out, only adds work. In one case the waits grew until the decoder had to be
  drained and restarted.
- **`low-latency` doesn't help,** nor do the decoder variants with `.lowlatency` in their name.

## Details

Time for one frame, straight from MediaCodec:

| | Without `operating-rate` | With 120 |
|---|---|---|
| 1080p | 35 ms | 30 ms |
| 4K | 69 ms | 59 ms |

FFmpeg with a VA-API driver on top of this decoder needed 16.8 s for 300 frames in 4K with the setting, and 19.8 s
without it. Software decoding with dav1d on 4 threads took 8.8 s. A 1080p HEVC clip went from 4.1 to 2.7 s with the
setting.

## Tested on

- The PKM110 with FFmpeg 8 and xp's VA-API driver, 30 September 2026. Firefox decodes AV1 through FFmpeg in the same
  way, but its frame rate wasn't measured for this page.
- On a Snapdragon 8 Gen 3 tablet, `operating-rate` and `low-latency` made no difference to AV1. After the first frame,
  each took 2 to 7 ms.
- Other MediaTek chips were not tested.

**Also searched as:** slow hardware decoding
