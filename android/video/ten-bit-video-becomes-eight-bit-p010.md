---
devices: [TB710FU]
component: MediaCodec's byte-buffer output for 10-bit video
status: workaround-tested
---

# 10-bit video comes out of MediaCodec as 8-bit unless you ask for P010

▤ Lenovo TB710FU · Android 16 · Snapdragon 8 Gen 3

- **Symptom:** a 10-bit or HDR video decodes without an error, but the pictures in the byte buffers have only 8 bits.
- **Cause:** Android converts them to the 8-bit format that was asked for.
- **Fix:** in the app: ask for `COLOR_FormatYUVP010` (Android 13 and later), then check the format you got.

## What to do

1. Find out whether the video has 10 bits: read its headers, or the profile, such as HEVC Main 10 or VP9 profile 2.
2. Check that the decoder lists a 10-bit profile and `COLOR_FormatYUVP010`.
3. Set `KEY_COLOR_FORMAT` to `COLOR_FormatYUVP010` (54) before `configure`.
4. After the start, read the color format from the output format. If it isn't 54, you are getting something else.

P010 has 16 bits a sample, with the 10 bits at the top. The stride is in bytes.

## How to check

Decode a few frames and compare them with FFmpeg's software decoder:

```sh
ffmpeg -i clip.mp4 -pix_fmt p010le -f framemd5 -
```

## Tested on

- Qualcomm's HEVC, VP9 and AV1 decoders, 30 September 2026, with four 1080p clips (HDR10, HLG, VP9 profile 2, 10-bit
  AV1). With P010, every frame was identical to FFmpeg's.
- Decoders of other makers were not compared. Output to a `Surface` is another path and isn't covered here.
- On Arm's Mali driver, P010 pictures can then look wrong for
  [another reason](../../graphics/mali/ten-bit-video-codes-too-high.md).

## References

- Android:
  [`COLOR_FormatYUVP010`](https://developer.android.com/reference/android/media/MediaCodecInfo.CodecCapabilities#COLOR_FormatYUVP010)

**Also searched as:** `COLOR_FormatYUV420Flexible` · banding
