---
devices: [CPH2343]
component: Qualcomm's hardware decoders and the limits in the vendor's codec file
status: workaround-tested
---

# A 4K hardware decoder fails to start with -10000, although the phone's codec file lists 4K

📱 OPPO CPH2343 · Android 13 (ColorOS 13) · Snapdragon 695 · Adreno 619

- **Symptom:** a decoder for 4K H.264 can be created, but `AMediaCodec_start` returns -10000. The vendor's codec file
  lists sizes up to 4096 × 2176.
- **Cause:** the decoders on this phone take at most 1920 × 1920. `MediaCodecInfo` reports that correctly, the file
  doesn't.
- **Fix:** in the app: ask `MediaCodecInfo` for the limits, and use software for larger video.
  - **Workarounds for users:** choose 1080p or less in the player.

## What to do

Call `getVideoCapabilities().isSizeSupported(width, height)` in Java before you create the decoder. The NDK has no list
of codecs before Android 16, so native code has to get the limits from Java.

Limits that `MediaCodecInfo` reported on three devices:

| Device | H.264 and HEVC | VP9 | AV1 |
|---|---|---|---|
| CPH2343, Snapdragon 695 | 1920 × 1920 | 1920 × 1920 | No hardware decoder |
| PKM110, Dimensity 8350 | 4096 × 4096 | 4096 × 2176 | Yes, limit not noted |
| TB710FU, Snapdragon 8 Gen 3 | 8192 × 8192 | 4096 × 4096 | 8192 × 8192 |

A TB336FU's hardware HEVC Main decoder reports 64 × 64 to 2560 × 1440. Its screen is 2560 × 1600, so a full-size
picture of it likely doesn't fit.

There is a [lower limit](firefox-black-blocks-qualcomm-av1-minimum-size.md) too.

## Details

**The same error after the end of a video:** on this phone, `AMediaCodec_dequeueOutputBuffer` also returns -10000 when
it is called again after the buffer marked as the end of the stream. Stop asking until you have flushed the decoder.

## Tested on

- The CPH2343, 29 September 2026. 1080p at 60 fps decoded in real time.
- The other two devices only for the limits they report.
- The TB336FU's HEVC Main range is from a single reading on 28 December 2026, not probed again. Its other codecs
  weren't checked.

## References

- Android: [`VideoCapabilities`](https://developer.android.com/reference/android/media/MediaCodecInfo.VideoCapabilities)

**Also searched as:** `AMEDIA_ERROR_UNKNOWN` · `media_codecs.xml` · c2.qti.avc.decoder · `BUFFER_FLAG_END_OF_STREAM`
