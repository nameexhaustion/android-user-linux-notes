---
devices: [PKM110]
component: FFmpeg's V4L2 encoders (h264_v4l2m2m, hevc_v4l2m2m) and the driver's buffer count
status: workaround-tested
---

# FFmpeg's `h264_v4l2m2m` encoder loses the last frames of a video

📱 OPPO PKM110 · Android 16 (ColorOS 16) · Dimensity 8350, Ubuntu's FFmpeg 8.0.1

- **Symptom:** a video encoded with `h264_v4l2m2m` or `hevc_v4l2m2m` is a little short. 10 to 20 of 300 frames were
  missing at the end, without an error.
- **Cause:** the `ffmpeg` program keeps finished packets waiting for the output file, and each holds one of the
  encoder's output buffers. By default there are only 4. If all of them are held while the encoder finishes, FFmpeg
  takes that for the end.
- **Fix:** in the V4L2 driver: raise the number of CAPTURE buffers to at least 16 in `VIDIOC_REQBUFS`. FFmpeg uses the
  number it gets.
  - **Workarounds for users:** try `-num_capture_buffers 16` (not tested here).

## What to do

A V4L2 driver may return more buffers than the program asked for. Do that for the encoder's CAPTURE queue.

**If FFmpeg stops with "Assertion frame failed" in `ffmpeg_enc.c` at the end,** look at `poll()`. While the encoder
finishes, `POLLIN` must mean that a buffer is ready. If `VIDIOC_DQBUF` then returns `EAGAIN`, FFmpeg's encoder aborts.
This happened in 1 to 3 of 6 runs with a stale wake-up, and in none of 17 after the fix. FFmpeg's decoder simply tries
again.

## How to check

```sh
ffmpeg -f lavfi -i testsrc2=size=1280x720:rate=30 -frames:v 300 -c:v h264_v4l2m2m -b:v 4M out.mp4
ffprobe -v error -count_frames -select_streams v -show_entries stream=nb_read_frames out.mp4
```

The second command should report 300 frames.

## Tested on

- A V4L2 encoder that xp provides on top of Android's MediaCodec, 1 October 2026. The frames were lost with MediaTek's
  encoders. With 16 buffers, all 300 frames arrived at 720p, 1080p and 4K, there and on a Snapdragon 8 Gen 3 tablet.
- V4L2 encoders of ordinary Linux kernels, such as the Raspberry Pi's, were not tested.

**Also searched as:** truncated video
