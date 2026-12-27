---
devices: [TB336FU]
component: "MediaTek's VP9 decoder c2.mtk.vp9.decoder"
status: reproduced
---

# MediaTek's VP9 decoder fails with -10000 before the first picture of a stream with three spatial layers (L3T3_KEY)

▤ Lenovo TB336FU · Android 15 · MediaTek MT6835 · Mali-G57

- **Symptom:** the decoder starts, takes a few units of input and then reports -10000 (`UNKNOWN_ERROR`). It never gives a
  format or a picture. Another VP9 video plays.
- **Cause:** the decoder component returns error `0xe`. What in the stream it can't handle is unknown.
- **Fix:** none known for the decoder. In the app: when it fails before the first picture, decode in software (not tried).

`L3T3_KEY` is a [scalability mode](https://www.w3.org/TR/webrtc-svc/): the same video in three sizes and three frame
rates within one stream. It is meant for video calls.

If only the [last frames are missing](v4l2-vp9-missing-last-frames.md), check how the V4L2 client handles a change of resolution.

## What to do

For authors of apps, and of drivers that offer MediaCodec to Linux programs:

1. Treat an error before the first output format as "this decoder can't play the stream". Don't wait for a picture.
2. Report it at once to the program that waits. A V4L2 driver should return `EIO` from `VIDIOC_DQBUF`. In xp the program at first
   got `EINVAL`, or waited until it was stopped.
3. If you choose what a call sends, try VP9 without spatial layers for such a receiver (not tested).

## How to check

Play the stream with Android's MediaCodec directly, and a plain VP9 clip as a control. In logcat, look for
`c2.mtk.vp9.decoder` and `0xe`.

| Clip | Input units taken | Output |
|---|---|---|
| L3T3_KEY, 320 × 180 to 1280 × 720 | 8, then the error | No format, no picture |
| Plain VP9, 1920 × 1080 | 300 | 300 pictures |

## Tested on

- ▤ TB336FU on 24 December 2026: one run of each clip in a small Android program. The same clip had failed in the same way in
  runs through xp's V4L2 driver. The control's pictures were counted, not compared.
- 📱 OPPO CPH2343 (Snapdragon 695) isn't affected: its decoder gave all 450 pictures of this clip, each equal to the
  reference, in both completed runs. One further attempt yielded no data to compare.
- One clip. Other modes with spatial layers, and other MediaTek chips, weren't tried. No real call was seen to fail.

**Also searched as:** scalable video coding · simulcast · `AMEDIA_ERROR_UNKNOWN`
