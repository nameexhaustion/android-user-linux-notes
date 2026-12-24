---
devices: [TB710FU, PKM110, CPH2343]
component: Programs that offer MediaCodec through another decoder interface, such as V4L2
status: workaround-tested
---

# Video is 1088 lines high instead of 1080, because MediaCodec doesn't know the size yet

▤ Lenovo TB710FU · Android 16 · Snapdragon 8 Gen 3<br>
📱 OPPO PKM110 · Android 16 (ColorOS 16) · Dimensity 8350<br>
📱 OPPO CPH2343 · Android 13 (ColorOS 13) · Snapdragon 695

- **Symptom:** a program that asks for the picture size right after the first packet waits for seconds, or gets 1920 ×
  1088. The frames then don't match those of a software decoder.
- **Cause:** MediaCodec reports its output format together with the first decoded frame, not after the headers. A
  decoder that holds frames back for reordering reports nothing after one packet.
- **Fix:** in the wrapper: read the size and the cropping from the stream's own headers.

## What to do

- For H.264 and HEVC, read the size and the crop from the SPS. For VP9 and AV1, read the frame or sequence header. V4L2
  drivers in the kernel answer from the headers too, and FFmpeg expects it.
- Don't use `stride` and `slice-height` before the first frame. On all three devices they were -1 until then.
- After the first frame, compare your numbers with MediaCodec's `crop`. For 1080p it was 0, 0, 1919, 1079, with both
  ends included.

A video of 1080 lines is stored as 1088, because H.264 works in blocks of 16. The crop removes the last 8.

## How to check

Decode an H.264 clip with B-frames (High profile, x264's default) and compare checksums with software:

```sh
ffmpeg -c:v h264_v4l2m2m -i clip.mp4 -f framemd5 hw.txt
ffmpeg -i clip.mp4 -f framemd5 sw.txt
```

## Tested on

- xp's V4L2 decoder on top of MediaCodec, with FFmpeg's `h264_v4l2m2m`, 29 September 2026. It waited 2 s and then took
  the coded size. With the size from the headers, the frames were correct.

## References

- Linux: [stateful decoder interface](https://docs.kernel.org/userspace-api/media/v4l/dev-decoder.html)
- Android: [`MediaCodec`](https://developer.android.com/reference/android/media/MediaCodec)

**Also searched as:** `VIDIOC_G_FMT` · `INFO_OUTPUT_FORMAT_CHANGED` · `AMediaCodec_getOutputFormat` · 1920x1088 · stride -1
