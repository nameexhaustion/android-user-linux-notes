---
devices: [TB710FU]
component: MediaCodec video encoder behind an OpenGL ES pass
status: timing-tested
---

# Screen mirroring falls 100–240 ms behind while scrolling: frames wait in the encoder

▤ Lenovo TB710FU · Android 16 · Snapdragon 8 Gen 3 · Adreno 750

- **Symptom:** touches reach the mirrored tablet at once, but the picture follows late while something scrolls. The
  bitrate also drops to almost nothing, although the network is fine.
- **Cause:** the mirroring tool changes the colours of each frame on the GPU before it encodes it. With that step, the
  encoder fell behind and frames queued inside it. Why it is slower then isn't known.
- **Fix:** in the mirroring tool: while the encoder holds three frames, keep only the newest one back. Don't count the
  time in the encoder as network delay.
  - **Workarounds for users:** if the tool corrects Night Light's tint, turn Night Light off on the mirrored device (not
    tried this way; the tests turned the correction off).

## What to do

1. **Limit the queue.** Count the frames that went into the encoder and haven't come out. At three, hold the next one, and
   replace it whenever a newer one arrives. Send it when the encoder returns a frame. At more than 60 fps, allow 50 ms of
   frames instead (not tested).
2. **Don't wait for ever.** The encoder may drop a frame without a word, so send the next one after a time limit.
3. **Measure the encoder's delay separately,** from a frame's capture to its output. Subtract it from the delay that the
   viewer sees before you
   [set the bitrate from it](remote-screen-lags-seconds-on-slow-wifi.md).
4. **Space frames evenly** if you use `max-fps-to-encoder`: one frame time less 1 ms. When they came closer together, the
   encoder threw more of them away.
5. **Draw the still picture again when a key frame is asked for.** The encoder makes one only from its next frame, and
   [a still screen sends none](remote-screen-stays-blurry-key-frame-never-comes.md).

## How to check

Log three times for each frame: capture, the end of the GPU work, and the encoder's output. Here the GPU work ended at
most 31 ms after capture. Late frames then took another 92–116 ms (median), and up to 238 ms, to leave the encoder and
reach the viewer.

Don't read pixels back while you measure. That alone raised the delay to 253 ms.

## Details

Delay from capture to arrival at the viewer while flinging the app list, above the fastest frame of the same run. Frames
that met a Wi-Fi stall are left out:

| Run | GPU step | Median | 90% within | Longest | Over 100 ms |
|---|---|---|---|---|---|
| 1 | Off | 18 ms | 32 ms | 68 ms | 0% |
| 2 | On | 45 ms | 147 ms | 179 ms | 20% |
| 3 | Off | 15 ms | 27 ms | 52 ms | 0% |
| 4 | On | 75 ms | 181 ms | 244 ms | 39% |

The tablet grew warmer meanwhile: Android's GPU cooling was at step 3 after runs 1 and 2, and at step 5 after runs 3 and 4.

With the GPU step on, before and after the fix:

| GPU cooling | Version | Median | 90% within | Longest | Over 100 ms | Frames per second | Bitrate |
|---|---|---|---|---|---|---|---|
| Step 3 | Before | 53 ms | 123 ms | 224 ms | 16% | 48 | 2.0 Mbit/s |
| Step 3 | After | **30 ms** | 48 ms | 112 ms | 0% | 43 | 13.4 Mbit/s |
| Step 5 | Before | 89 ms | 177 ms | 241 ms | 45% | 48 | 2.6 Mbit/s |
| Step 5 | After | **30 ms** | 70 ms | 120 ms | 2% | 42 | 3.0 Mbit/s |

- **More frames were saved later.** The even spacing from step 4 came after this table. It cut the frames that the encoder threw
  away from 22–37 to 3–9 per run, with about the same delay.
- **The cost** is about 5 frames per second while the picture moves.
- **The bitrate** fell because the tool took the encoder's queue for a slow network. In the last run the network really was
  slow, with 754 ms of its own queue.
- **What didn't help,** in one run each: a high-priority EGL context made it worse, and limiting the GPU to one frame at a
  time changed nothing.
- **Wi-Fi was a second cause of delay.** The tablet's connection stopped for 100 ms to 1 s now and then. The reason isn't
  known, and this fix doesn't change it.

## Tested on

- xp's remote screen on the TB710FU, HEVC at 3200×2000 and 60 fps, 23 December 2026. The delays come from a test viewer.
  The new version wasn't measured in the app's own viewer.

**Also searched as:** encoder latency · scrcpy · remote screen lag · bitrate drops · colour correction · backlog
