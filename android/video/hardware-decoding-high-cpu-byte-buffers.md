---
devices: [TB710FU, PKM110, CPH2343]
component: MediaCodec's byte-buffer output
status: timing-tested
---

# Hardware video decoding still takes most of a CPU core

▤ Lenovo TB710FU · Android 16 · Snapdragon 8 Gen 3<br>
📱 OPPO PKM110 · Android 16 (ColorOS 16) · Dimensity 8350<br>
📱 OPPO CPH2343 · Android 13 (ColorOS 13) · Snapdragon 695

- **Symptom:** an app decodes with a hardware decoder, but its CPU use is high.
- **Cause:** the app reads the frames as byte buffers. Android then copies every frame out of the decoder's own memory,
  inside the app's process.
- **Fix:** in the app: let the decoder write to a `Surface`, for example an `AImageReader`'s, and use the frames on the
  GPU.

## What to do

- Give `AMediaCodec_configure` the window of an `AImageReader` with the format `AIMAGE_FORMAT_PRIVATE`, and import each
  image's `AHardwareBuffer` into OpenGL or Vulkan.
- To only show the video, give it a `SurfaceView`'s window. No frame passes through your code then.
- Take care not to hold [more images than the reader allows](screen-share-freezes-imagereader-limit.md).
- If you must have the bytes, plan for the cost. It is higher per frame at a steady 60 fps than at full speed, because
  the CPU clocks down between frames.

## Details

Playing 1080p H.264 at 60 fps for 10 s, in percent of one core:

| Device | The app, byte buffers | Of that, the app's own second copy |
|---|---|---|
| TB710FU | 27–32% | 8% |
| PKM110 | 86–94% | 26–29% |
| CPH2343 | 66–90% | 20–26% |

The rest is mostly MediaCodec's copy. All three still played in real time.

With 4K H.264 at 30 fps in Chrome on the TB710FU, the app went from 22% to 10% of a core when frames were written on the
GPU instead.

## Tested on

- xp's V4L2 and VA-API decoders on top of MediaCodec, 29 and 30 September 2026. Surface output was measured on the
  TB710FU only, with one run each.

**Also searched as:** `AMediaCodec_getOutputBuffer` · ByteBuffer · zero-copy · high CPU · 1080p60
