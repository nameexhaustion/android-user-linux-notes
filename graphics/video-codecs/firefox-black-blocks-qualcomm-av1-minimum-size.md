---
devices: [YLE-W09, TB710FU]
component: Qualcomm AV1 decoder (c2.qti.av1.decoder)
status: observed
---

# Black blocks in Firefox when a WebCodecs AV1 region is smaller than Qualcomm's decoder accepts

▤ Honor YLE-W09 · Android 16 · Snapdragon 8 Gen 5<br>
▤ Lenovo TB710FU · Android 16 · Snapdragon 8 Gen 3

- **Symptom:** a remote desktop in Firefox shows stair-shaped black areas that stay until a forced
  refresh.
- **Cause:** Qualcomm's AV1 decoder needs at least 96 × 96 pixels. Given a region 64 pixels high, it
  accepts the input and never returns a frame, and Firefox then shows the empty black surface.
- **Fix:** in the video driver or web client: compare both dimensions with the decoder's advertised
  minimum and decode smaller streams in software. In the web client: drop a video frame that newer
  tiles have already replaced.

![Black blocks with stair-shaped edges cover part of a remote desktop in Firefox. After a refresh the desktop is whole.](assets/firefox-av1-black-tiles.svg)

*Illustration. The 64-pixel grid and the stair shape are from the report, the desktop and the position are invented.*

## What to do

- **In a video driver or decoder wrapper,** report the decoder's real minimum and refuse a smaller
  stream when the session is created, so that the client can choose software decoding. With VA-API,
  report `VASurfaceAttribMinWidth` and `VASurfaceAttribMinHeight`, and return
  `VA_STATUS_ERROR_RESOLUTION_NOT_SUPPORTED` from `vaCreateContext`.
- **In a web client that decodes regions with WebCodecs,** make regions at least 96 pixels in both
  directions, and discard a decoded frame that arrives after newer content for the same area.

## How to check

Read the minimum from the `media_codecs*.xml` files in `/vendor/etc`, or from
`MediaCodecInfo.VideoCapabilities`. Then decode one 448 × 64 and one 448 × 128 AV1 stream. An affected
path accepts the first and returns nothing.

Blocks of 1024 × 512 pixels are a different fault, in
[Firefox's page tiles](../adreno/firefox-stale-tiles-zink-norp.md).

## Details

The remote desktop was drawn from 64 × 64 tiles, with an AV1 region for changing content, and opened
a decoder for each region. For the 64-pixel-high regions the size was raised to 96 on the way to the
codec, which took the pictures and gave nothing back. Firefox stopped waiting after ten seconds and
showed the surface anyway. By then the client had already repaired those tiles, so the late black
frame was painted over good content.

xp now reports the minimum from its VA-API driver. On the YLE-W09 that driver reports 96 × 96 for
AV1, H.264, HEVC and VP9, refuses 448 × 64 and opens 448 × 128.

## Tested on

- The blocks were seen on both tablets, the refusal was checked on the YLE-W09 with a small VA-API
  client.
- Firefox's switch to software after a refusal was not watched.
- A 768 × 1122 region failed in the same way for an unknown reason, so the minimum size does not
  explain every missing frame.

**Also searched as:** black staircase
