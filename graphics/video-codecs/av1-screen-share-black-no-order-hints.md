---
devices: [YLE-W09]
component: Drivers that rebuild AV1 frame headers from VA-API parameters
status: workaround-tested
---

# An AV1 screen share in a call is black, while other AV1 video plays

▤ Honor YLE-W09 · Android 16 (MagicOS 10) · Snapdragon 8 Gen 5

- **Symptom:** in a Google Meet call in Chrome for Linux, the shared screen (AV1) is black. The cameras (VP9) and AV1 on
  YouTube play.
- **Cause:** the video driver, xp's own, wrote one bit too many into each frame's header. That happens only in streams
  without order hints, as WebRTC makes them. Qualcomm's decoder dropped those frames without an error.
- **Fix:** in the VA-API driver: write `use_ref_frame_mvs` only if the stream has order hints.
  - **Workarounds for users:** turn off hardware video decoding in Chrome (not tested).

**This was a fault in xp's driver, not in Chrome or the decoder.** The page is for anyone else who turns VA-API's
parameters back into an AV1 stream, for example for MediaCodec or V4L2.

![A video call with a shared screen and three people, twice. On the left the shared screen is black while the people are visible. On the right it shows a slide with a bar chart.](assets/shared-screen-black-in-call.svg)

*Illustration with an invented call and slide.*

## What to do

VA-API passes `enable_order_hint` and `use_ref_frame_mvs`, but not `enable_ref_frame_mvs`. The AV1 specification reads
that one only if order hints are on. Without them it is 0, and then `use_ref_frame_mvs` isn't in the frame header at
all.

```c
/* wrong */
if (!error_resilient_mode)
    put_bit(use_ref_frame_mvs);

/* right: without order hints, the sequence can't enable it */
if (!error_resilient_mode && enable_order_hint)
    put_bit(use_ref_frame_mvs);
```

This is for frames that aren't intra-only and a sequence header that enables the tool whenever order hints are on. Go
through the other fields that depend on order hints in the same way.

## How to check

Test with a stream like WebRTC's, not only with files from a normal encoder. libaom's real-time mode with
`enable-order-hint=0` makes one. YouTube's AV1 has order hints and never showed the fault.

The sign is a decoder that returns every key frame and nothing in between. In Chrome's log: "Too many frames backed up
in the decoder".

## Tested on

- In a test page on the YLE-W09, 6 November 2026: 461 of 462 frames came out at 30 fps, and 112 of 112 at 5 fps. Before,
  only key frames did. The Meet call itself wasn't repeated.
- On an x86-64 computer with a software decoder: 90 of 90 frames correct, 1 of 90 before.
- The silent drop was seen with this device's decoder only. Other VA-API drivers weren't checked for the fault.

## References

- AV1 specification:
  [`uncompressed_header` and `sequence_header_obu`](https://github.com/AOMediaCodec/av1-spec/blob/master/06.bitstream.syntax.md)
- WebRTC:
  [`libaom_av1_encoder.cc`](https://webrtc.googlesource.com/src/+/refs/heads/main/modules/video_coding/codecs/av1/libaom_av1_encoder.cc),
  which turns order hints off

**Also searched as:** VADecPictureParameterBufferAV1 · c2.qti.av1.decoder
