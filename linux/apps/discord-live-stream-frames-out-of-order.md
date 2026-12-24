---
devices: [TB710FU, TB336FU]
component: VA-API drivers that get their frames later, with live streams in Chrome
status: workaround-tested
---

# A Discord stream in Chrome shows frames out of order: the picture jumps back for a moment

▤ Lenovo TB710FU · Android 16 · Snapdragon 8 Gen 3<br>
▤ Lenovo TB336FU · Android 15 (ZUI 17) · MediaTek MT6835

- **Symptom:** while you watch a live stream, the picture now and then jumps back to a slightly older moment and forward
  again. Each picture is intact.
- **Cause:** Chrome doesn't ask the VA-API driver whether a frame is finished. The driver returned before the decoder had
  delivered, so Chrome drew the older frame that the buffer still held.
- **Fix:** in the video driver: make the *drawing* wait for the frame. Waiting in `vaEndPicture` is enough on a fast
  decoder, but froze a 1080p60 stream on a slower one.
  - **Workarounds for users:** turn off "Hardware-accelerated video decode" in `chrome://flags` (not tested for this
    fault).

![Eight numbered frames of a live stream at sunset. The sun goes down and a balloon drifts to the right and sinks. Without the wait, frame 3 shows frame 1 again, with the sun and the balloon back up. With the wait both keep going down until the moon is out.](assets/live-stream-frames-out-of-order.svg)

*Illustration. The scene, the sunset and the order of the frames are invented. Each colour of the sky stands for one moment of the stream.*

## What to do

This is for drivers that sit on another decoder API, such as Android's `MediaCodec` or V4L2. Chrome relies on the kernel to
hold back a buffer that is still being written (implicit sync), and such a driver has no fence for that.

**1. If the decoder returns each frame right after its own data,** and does so well within a frame's time, wait in
`vaEndPicture`:

- Wait only for live streams. A player that decodes ahead loses speed if every picture waits.
- Tell the two apart by the time between `vaEndPicture` returning and the next call. xp takes a mean of more than 4 ms as
  live.
- **Leave out the gaps after a call that had to wait.** The wait makes Chrome late, so its next picture is already there and
  it seems to be decoding ahead. With those gaps counted, a 60 fps stream whose frames took 3–29 ms lost its wait, and the
  frames were out of order again.
- Chrome may hold [one lock for all videos](two-videos-freeze-chromium-vaapi-lock.md) during that wait.

**2. If the decoder needs several frames in flight to keep up,** don't wait in `vaEndPicture`. Put the wait where the
picture is drawn:

- Give each surface a counter that both sides can read: the frame due, and the frame delivered.
- Before the GPU work that reads the surface is submitted, wait until the due frame is there, with a limit (100 ms in xp).
- **Do it at every use, not only at the import.** Chrome imports each surface of its pool once and draws all later frames
  from that import. With Mesa's Zink, a Vulkan layer can notice each use: Zink calls `vkGetMemoryFdKHR` for the buffer
  whenever a batch takes it back. Skip the requests right after a submit that follow a `vkGetSemaphoreFdKHR` for one of its
  signal semaphores: there Zink only attaches its fence, and the next frame may already be due.
- Don't wait again for a frame that already ran into the limit. It may never come, for example after packet loss, and
  every redraw would then pause.

## How to check

Watch a 60 fps stream with steady movement, and record the screen. To rule the video hardware in or out, compare with
hardware decoding turned off. FFmpeg won't show the fault, because it asks for each frame with `vaSyncSurface`.

To find out which case you have, feed the decoder one picture at a time, wait for each frame, and count frames per second.
If that is below the stream's rate, use the second way.

## Details

| Step | Device | Result with a Discord stream |
|---|---|---|
| No wait for the last two frames | TB710FU | jumps back to older frames |
| Wait in `vaEndPicture` for live streams | TB710FU | no jumps reported, until a 60 fps stream was mistaken for decoding ahead |
| The same, without the gaps after a wait | not recorded | no result recorded |
| The driver waits only with decoders that can use decode order | TB336FU | out of order now and then |
| Wait in `vaEndPicture` there too | TB336FU | the 60 fps stream freezes |
| Wait when drawing | TB336FU | not checked with Discord |

**Why the wait froze the stream:** fed one picture at a time, the TB336FU's `c2.mtk.avc.decoder` returned each 1080p
frame 14.7 ms after its data (median), but the whole clip ran at only 33.7 fps. Without the wait, the same stream had not frozen. The decoder held no frames back in streams without
B-frames, and `low-latency` made no difference.

| Clip on the TB336FU, one picture at a time | Frames per second |
|---|---:|
| H.264 720p60, baseline | 42 |
| H.264 720p60, baseline, with `low-latency` | 43 |
| H.264 1080p60, High, no B-frames | 33.7 |

Three faults look similar:

- frames [far apart in an AV1 clip](chrome-video-jumps-back-and-forth-vaapi-av1.md);
- [old scenes after seeking](../../graphics/video-codecs/chrome-old-frames-after-seeking-mediatek.md), where Chrome gets
  hundreds of pictures ahead of the decoder;
- a stream that [stops for good](../../android/video/screen-share-freezes-imagereader-limit.md) at the sender.

## Tested on

- Discord in Chrome for Linux, with xp's own VA-API driver on Android's decoders, 12 October to 1 November 2026. The
  versions of Chrome were not recorded.
- The decoder was measured on the TB336FU by itself, without Chrome.
- The last step was built and reviewed. Whether Discord then plays smoothly on the TB336FU wasn't recorded.
- Mesa's and Intel's drivers were not tested, and nothing here suggests that they have the fault.

**Also searched as:** out-of-order playback · stream jumps back · Go Live · livestream · stale frames · WebRTC · stutter
