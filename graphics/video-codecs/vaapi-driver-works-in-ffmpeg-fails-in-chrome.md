---
devices: [TB710FU]
component: VA-API drivers built on another decoder API, such as MediaCodec or V4L2
status: workaround-tested
---

# A VA-API video driver works in FFmpeg but fails in Chrome

▤ Lenovo TB710FU · Android 16 · Snapdragon 8 Gen 3

- **Symptom:** a driver decodes everything correctly in FFmpeg. In Chrome, AV1 fails at the first picture, or a window
  shows a frame before it has been decoded.
- **Cause:** Chrome uses VA-API differently. It sends AV1's data before the tiles' parameters, and it doesn't call
  `vaSyncSurface` for the video it shows.
- **Fix:** in the VA-API driver: accept the buffers of a picture in any order, and make a frame's completion visible
  without `vaSyncSurface`.

This page is for people who write such drivers. xp has one on top of Android's MediaCodec.

## What to do

1. **Collect first, check later.** For each AV1 picture, Chrome sends the picture parameters, one data buffer, then one
   parameter buffer for each tile. FFmpeg sends parameters before data. Keep what comes and put it together in
   `vaEndPicture`.
2. **Don't rely on `vaSyncSurface`.** Chrome expects the kernel to hold back whoever reads the surface until it is
   finished (implicit sync). If your decoder can't provide that, wait in `vaEndPicture`. For decoders that return frames
   in display order, waiting for each frame would block, so limit how far
   [Chrome may run ahead](chrome-old-frames-after-seeking-mediatek.md) instead,
   or [make the drawing wait](../../linux/apps/discord-live-stream-frames-out-of-order.md).
3. **Work out what VA-API leaves out.** A driver that rebuilds the stream also needs:

   | Missing | What to do |
   |---|---|
   | How many frames H.264 and HEVC may hold back for reordering | Learn it from the pictures' order numbers. When it grows, restart from the last key frame |
   | AV1's `refresh_frame_flags`, which say where a frame is stored | Keep the decoder's 8 slots yourself, and compare each picture's `ref_frame_map` with the one before |
   | AV1's `enable_ref_frame_mvs` | [Write it only with order hints](av1-screen-share-black-no-order-hints.md) |

4. **Pack rebuilt AV1 the way encoders do.** On an OPPO PKM110, MediaTek's AV1 decoder (`c2.mtk.av1`) gave
   no frame, or took no more input after 18 frames, until the driver did this:
   - write each picture as one frame OBU, not as a frame header OBU followed by a tile group OBU;
   - turn on superres, loop restoration and separate UV delta quantizers in the sequence header only once
     a frame uses one. Then feed again from the key frame;
   - put a hidden frame into the same temporal unit as the next shown one, never into a unit of its own.
5. **Don't hold one lock while you wait.** Chrome already has
   [a lock of its own](../../linux/apps/two-videos-freeze-chromium-vaapi-lock.md).

## How to check

Test with Chrome as well as FFmpeg, with an AV1 clip that has several tiles and with a live stream. `vainfo` only shows
that the driver loads.

## Tested on

- Chrome 154 and FFmpeg 8 with xp's driver, 30 September 2026. After the change in step 1, Chrome decoded H.264, HEVC,
  VP9 and AV1 at 1080p.
- Step 4: the PKM110, 30 September 2026. Repacked like this, a recording of what the driver had sent decoded in full,
  all 300 frames. Other decoders weren't tried with the old packing. FFmpeg's 1080p AV1 then matched software decoding,
  but [slowly](mediatek-av1-slow-one-frame-at-a-time.md).
- Chrome's order for AV1 was still the same in Chromium's source on 23 December 2026.
- Drivers from Mesa and Intel weren't looked at.

## References

- Chromium:
  [`av1_vaapi_video_decoder_delegate.cc`](https://github.com/chromium/chromium/blob/main/media/gpu/vaapi/av1_vaapi_video_decoder_delegate.cc)
- libva: [`va_dec_av1.h`](https://github.com/intel/libva/blob/master/va/va_dec_av1.h)

**Also searched as:** vaRenderPicture · VASliceDataBufferType · VASliceParameterBufferAV1 · slice data without slice parameters · `max_num_reorder_frames` · libva driver · `OBU_FRAME`
