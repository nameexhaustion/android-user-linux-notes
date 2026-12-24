---
devices: [TB710FU]
component: Qualcomm video decoder (c2.qti) through MediaCodec, output order
status: workaround-tested
---

# Qualcomm's decoder holds frames back when a program needs each one at once

▤ Lenovo TB710FU · Android 16 · Snapdragon 8 Gen 3

- **Symptom:** a program sends one picture to MediaCodec and waits for that picture. Nothing comes until it has sent
  several more, so it hangs or drops most frames. Firefox lost 219 of 228 frames of a 4K H.264 video this way.
- **Cause:** the decoder returns frames in display order. It holds as many as the video's headers allow for
  reordering.
- **Fix:** in the program: ask for decode order with two MediaCodec keys. Each frame then comes right after its own
  data.

## What to do

This is for programs that reorder frames themselves, such as VA-API and V4L2 drivers, and for streams without
reordering, such as remote desktops. An ordinary player needs display order and should leave the keys out.

Set both before `configure()`, for decoders whose name starts with `c2.qti.`:

| Key | Value |
|---|---|
| `low-latency` (`MediaFormat.KEY_LOW_LATENCY`) | 1 |
| `vendor.qti-ext-dec-picture-order.enable` | 1 |

**Frames now come in the order you sent them.** Videos with B-frames play out of order unless your program sorts them
by timestamp. VA-API expects decode order, so a VA-API driver has nothing to sort.

A V4L2 driver can offer this to programs through the standard controls `V4L2_CID_MPEG_VIDEO_DEC_DISPLAY_DELAY_ENABLE`
and `V4L2_CID_MPEG_VIDEO_DEC_DISPLAY_DELAY`, with a delay of 0.

MediaTek's decoder on a Dimensity 8350 kept its order with `low-latency` set. There you have to keep sending data
until the frame comes.

## How to check

Decode a clip with B-frames and log the timestamps. In display order they only rise. In decode order they jump back
and forth, and each output follows its own input.

## Tested on

- H.264, HEVC and AV1 on the TB710FU, 30 September 2026, with xp's VA-API driver. Firefox then showed all 300 frames
  of the 4K H.264 clip. VP9 wasn't switched to decode order.
- The vendor key isn't documented by Android. Other Snapdragon chips were not checked for this page.

**Also searched as:** `DEC_DISPLAY_DELAY`
