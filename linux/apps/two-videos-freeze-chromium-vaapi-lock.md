---
devices: [TB710FU, CPH2343]
component: Chromium's process-wide VA-API lock
status: workaround-tested
---

# Two streams freeze in Discord or play at a low frame rate in Chrome

▤ Lenovo TB710FU · Android 16 · Snapdragon 8 Gen 3 · Adreno 750<br>
📱 OPPO CPH2343 · Android 13 · Snapdragon 695 · Adreno 619

- **Symptom:** one Discord Go Live stream plays on the TB710FU. Open a second and both freeze,
  even though the decoder keeps producing frames for both.
- **Cause:** in Discord, Chromium's GPU process holds one lock across all streams for this driver.
  While `vaEndPicture` waits for one stream's frame, the other stream can't make its next VA-API call.
- **Fix:** use the VA-API driver's own name. Return from `vaEndPicture` without waiting for the frame, and
  [wait when it is drawn](discord-live-stream-frames-out-of-order.md). This wasn't rechecked in Discord.
- **In [Chrome 159 on the CPH2343](#playback-in-chrome-159-on-the-cph2343),** two H.264 videos kept playing, but
  slowly. With both driver changes together, each video reached nearly 30 frames per second (fps) with 30 fps input
  but fell well short of 60 fps with 60 fps input. The test didn't establish the cause of the slowdown or which change
  helped.

![Numbered frames with two live streams side by side, a balloon and a sailing boat at sunset. In the first row both stop after frame 2. In the second row both move on until the moon is out.](assets/two-streams-freeze.svg)

*Illustration. The scenes and the moment of the freeze are invented. The second row shows the intended result.*

## What to do

This matters if you write a VA-API driver for a decoder Mesa doesn't cover, such as Android's
`MediaCodec` or V4L2.

- **Don't wait inside a VA-API call.** Two streams then fit under the lock, as the table below shows.
- Chromium's `IsThreadSafeDriver` (in `vaapi_wrapper.cc`) lifts the lock only for Mesa and Intel iHD, which it knows by
  the start of the vendor string. For Mesa the match depends on the version:
  - Releases 159.0.8154.112, 161.0.8219.4 and 162.0.8222.0 want exactly `Mesa Gallium driver`.
  - The main branch accepts `mesa gallium` in upper or lower case.
- The `GlobalVaapiLock` feature flag can't lift it for any other driver.
- **Don't borrow Mesa's name to lift the lock.** Since 17 December 2026
  Chromium's main branch, on Linux by default, blocks hardware decoding for Mesa names without a version or with one
  below 25.0.5. The video is then decoded in software. The three releases above don't have this block yet. Don't claim
  a Mesa version to get past this check. Other programs also change their behaviour for Mesa: GStreamer's `va` plugin
  picks other H.264 encoding formats, for example.

## How to check

Log how long each `vaEndPicture` takes. Multiply by the frames per second of all streams together. Near
one second of waiting per second of video, the lock is full.

In Discord, the log of a frozen stream says `Too many frames backed up in the decoder`, although the
decoder itself keeps up.

## Simulating Chromium's lock on the TB710FU

One FFmpeg process made Chromium's calls for all the 1080p60 streams. The test switched the lock
on and off directly, independent of the driver's name.
Ten seconds of video should take about ten seconds. With the lock and the wait, two streams just about kept up
and three fell well behind. Without the lock, two and four kept up. Without the wait, only two were tested.

| Streams | One lock | Time in `vaEndPicture` | 10 s of video took |
|---:|---|---:|---:|
| 1 | yes | 8.8 ms | 9.6 s |
| 2 | yes | 8.0 ms | 9.95–10.4 s |
| 3 | yes | 7.4–8.2 ms | 13.8–15.3 s |
| 2 | yes, without the wait | 0.1 ms | 9.6 s |
| 2 and 4 | no | not measured | 9.7–9.9 s |

In Discord a frame took about 13 ms. Two 60 fps streams would need 1.56 s of lock time per second, so
each got about 30 fps and WebRTC then dropped its frames.

## Playback in Chrome 159 on the CPH2343

Chrome played two H.264 videos together in a separate profile. The old driver borrowed Mesa's name.
The new driver used its own name, so Chromium kept the lock. It also moved the wait out of
`vaEndPicture`. The new driver showed about three to four times as many frames.

| Source rate per video | Frames shown per video in 8 s, old driver | New driver |
|---|---:|---:|
| 30 fps | 77 and 75 | 235 and 233 |
| 60 fps | 68 and 67 | 276 and 275 |

At 60 fps each video still fell short of 480 frames. Across the Chrome tests, CPU use rose from
27% to 46–51% as Chrome showed more frames.

## Tested on

- TB710FU in xp, running x86 Discord under FEX. The freeze was seen in Discord. The timings in the
  first table come from FFmpeg, where two and four streams decoded without errors with the lock off.
- CPH2343 in xp, running Chrome 159 with H.264. The new driver wasn't rechecked in Discord.
- Chromium's code was read in October 2026, and again on 24 and 25 December 2026.

## References

- Chromium: [vaapi_wrapper.cc](https://chromium.googlesource.com/chromium/src/+/refs/heads/main/media/gpu/vaapi/vaapi_wrapper.cc) (`IsThreadSafeDriver`) lets only Intel's iHD and
  Mesa's Gallium drivers run without the lock.
- Chromium: [the block for older Mesa drivers](https://github.com/chromium/chromium/commit/1a2701211fa4), 17 December 2026.

**Also searched as:** Electron
