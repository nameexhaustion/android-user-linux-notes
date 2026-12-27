---
devices: [CPH2343]
component: "V4L2 decoder client"
status: workaround-tested
---

# A V4L2 client misses the last 50 or 51 frames of a VP9 clip that changes resolution

📱 OPPO CPH2343 · Android 13 · Snapdragon 695 · Adreno 619

- **Symptom:** a test program reads 399 or 400 of 450 frames. Every frame it reads matches the reference.
- **Cause:** the program mistakes the last buffer at the old resolution for the end of the stream.
- **Fix:** in the client, keep handling resolution changes after sending the last input. The decoder needed no change.

If the decoder fails **before the first picture**, see [MediaTek's VP9 decoder error on the same clip](mediatek-vp9-spatial-layers-decoder-error.md).

## What to check on `LAST`

Once the client has sent all the compressed video, it still has to collect the remaining pictures. This is called
*draining* the decoder. In this VP9 clip (`L3T3_KEY`), pictures cycle through 320 × 180, 640 × 360 and 1280 × 720.
In one run the size changed after picture 406, with all 150 input units already queued.

The [Linux V4L2 decoder API](https://docs.kernel.org/userspace-api/media/v4l/dev-decoder.html) uses
`V4L2_BUF_FLAG_LAST` for both the last buffer before a resolution change and the end of a drain. In either case,
trying to read another decoded picture from the same `CAPTURE` queue can give `EPIPE` from `VIDIOC_DQBUF`.
Keep any picture in the flagged buffer. Check for a pending `V4L2_EVENT_SOURCE_CHANGE` and handle the new
resolution before deciding the stream is over.

The test program could also handle this clip without change notifications. On `LAST` or `EPIPE` during the drain,
it read the `CAPTURE` format with `VIDIOC_G_FMT` before dismantling the queue. If the dimensions changed, it
rebuilt the queue for the new size and kept reading. Otherwise it stopped. Comparing dimensions alone could miss
a change to another size and back with no picture in between. That case wasn't tested.

## Tested on

📱 OPPO CPH2343 on 24 December 2026. Both completed runs with the corrected client matched all 450 reference
frames by size and hash. H.264 also matched in one run with size changes (210 frames) and one at a fixed size
(90 frames). One further attempt per clip returned no data to compare.

**Also searched as:** spatial layers · end of stream · EOS · dynamic resolution change
