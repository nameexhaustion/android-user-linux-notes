---
devices: [TB710FU]
component: "Qualcomm H.264 encoder (c2.qti.avc.encoder), constant bit rate"
status: workaround-tested
---

# Qualcomm's H.264 encoder stalls after a few seconds when frame timestamps are too close together

▤ Lenovo TB710FU · Android 16 · Snapdragon 8 Gen 3

- **Symptom:** hardware encoding of a WebRTC stream stops after about 175 frames. No error is reported.
- **Cause:** the timestamps claimed 214–714 frames per second for a stream of 30. At a constant bit rate, the encoder
  shared its data among that many frames, had far too little for each, and skipped one. The code waited forever for
  the skipped frame.
- **Fix:** in the code that feeds `MediaCodec`: never put timestamps closer together than the frames really arrive.

## What to do

**Timestamps.** For each frame, step the time by the larger of these two:

- the frame time that the program claims, `1 / fps`;
- the real time since the last frame.

Keep exact `n / fps` times when the input is faster than real time, as when a file is converted. Otherwise the result
would play at the wrong speed.

**Don't trust the frame rate that Chrome gives.** For a canvas at 30 frames per second, its WebRTC code claimed several
hundred. Limiting `KEY_FRAME_RATE` instead of the timestamps didn't help.

**Don't wait forever.** An encoder may skip a frame at a constant bit rate, so give the wait for its output an end.

## How to check

Log the timestamp of every input buffer and of every output. With this fault, the inputs are 1.4–4.7 ms apart in a
stream of 30 frames per second, and one of them has no output.

## Details

Each frame got about 1.6 KB, while its content needed about 8 KB.

After the change, a WebRTC loopback in Chrome encoded 574 of 575 frames at 720p and 578 of 579 at 1080p, at about 30
frames per second. Each encoded frame came out.

## Tested on

- TB710FU, on 5 October 2026, with Chrome for Linux in xp, whose VA-API driver uses `MediaCodec`. An Android app with
  the same timestamps wasn't tried.

## See also

- [MediaTek's encoder stalls](mediatek-encoder-stalls-operating-rate.md) for another reason

**Also searched as:** presentationTimeUs · `KEY_BITRATE_MODE` · CBR · canvas.captureStream · frame skip
