---
devices: [PKM110]
component: MediaTek video encoder (c2.mtk) with MediaFormat.KEY_OPERATING_RATE
status: reproduced
---

# MediaTek's video encoder drops to 6 frames per second when `operating-rate` is set

📱 OPPO PKM110 · Android 16 (ColorOS 16) · Dimensity 8350

- **Symptom:** an app encodes one frame at a time and waits for each result. With `operating-rate` at 240, 225 of 300
  frames stalled, and the encoder managed 5.9 frames per second.
- **Cause:** not known. The setting should only tell the encoder how fast it has to run.
- **Fix:** in the app: leave `operating-rate` out for MediaTek's encoders (names starting with `c2.mtk.`).

## What to do

For low delay, these settings worked instead:

| Key | Value |
|---|---|
| `latency` | 1 |
| `max-bframes` | 0 |
| `priority` | 0 |
| `frame-rate` | the real rate |

Each frame's data then came before the next frame was needed:

| Waiting for each frame, 1080p | Delay, median | Frames per second |
|---|---|---|
| MediaTek, Dimensity 8350 | 25 ms | 32–40 |
| Qualcomm, Snapdragon 8 Gen 3 | 18 ms | about 55 |

For more frames per second, don't wait for each one. The same MediaTek encoder reached 99 frames per second at 1080p
when it was fed freely. It then holds up to 7 frames.

MediaTek's *decoders* are different: there, `operating-rate` [makes AV1 a little
faster](mediatek-av1-slow-one-frame-at-a-time.md).

## How to check

Log the time between `queueInputBuffer` and the matching output, once with the key and once without it.

## Tested on

- H.264 and HEVC encoders on the PKM110 with a small NDK program, 1 October 2026. Only the value 240 was tried.
- Other MediaTek chips were not tested.

## See also

- [Chrome for Linux doesn't use MediaTek's H.264 encoder](chrome-software-encoding-mediatek-h264-vbr-only.md), with
  the setting that keeps this encoder to a low bitrate
- [No codec configuration from MediaTek's encoder](mediatek-encoder-no-codec-config-prepend.md)

**Also searched as:** c2.mtk.avc.encoder · c2.mtk.hevc.encoder · encoder stall · low latency
