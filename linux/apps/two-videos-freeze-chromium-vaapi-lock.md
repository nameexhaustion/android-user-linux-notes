---
devices: [TB710FU]
component: Chromium's process-wide VA-API lock
status: workaround-tested
---

# Two live videos freeze in Chrome or Discord because one lock covers every VA-API call

▤ Lenovo TB710FU · Android 16 · Snapdragon 8 Gen 3 · Adreno 750

- **Symptom:** in Discord, one Go Live stream plays. Open a second and both freeze.
- **Cause:** Chromium holds one lock around every VA-API call in its GPU process, unless the driver's
  vendor string says Mesa or Intel iHD. If the driver waits for a frame inside `vaEndPicture`, all
  streams take turns behind that lock.
- **Fix:** in the VA-API driver: return from `vaEndPicture` without waiting for the frame, and
  [wait when it is drawn](discord-live-stream-frames-out-of-order.md).

![Numbered frames with two live streams side by side, a balloon and a sailing boat at sunset. In the first row both stop after frame 2. In the second row both move on until the moon is out.](assets/two-streams-freeze.svg)

*Illustration. The scenes and the moment of the freeze are invented. The second row is the intended result, which was not rechecked in Discord.*

## What to do

This matters if you write a VA-API driver for a decoder Mesa doesn't cover, such as Android's
`MediaCodec` or V4L2.

- **Don't wait inside a VA-API call.** Two streams then fit under the lock, as the table below shows.
- Chromium's `IsThreadSafeDriver` (in `vaapi_wrapper.cc`) lifts the lock only for Mesa and Intel iHD, which it knows by
  the start of the vendor string. For Mesa the match depends on the version:
  - Releases 159.0.8154.112, 161.0.8219.4 and 162.0.8222.0 want exactly `Mesa Gallium driver`.
  - The main branch accepts `mesa gallium` in upper or lower case.
- The `GlobalVaapiLock` feature flag can't lift it for any other driver.
- **Don't borrow Mesa's name to lift the lock.** The tests here used a borrowed name. Since 17 December 2026
  Chromium's main branch, on Linux by default, blocks hardware decoding for Mesa names without a version or with one
  below 25.0.5. The video is then decoded in software. The three releases above don't have this block yet. Don't claim
  a Mesa version to get past this check. Other programs also change their behaviour for Mesa: GStreamer's `va` plugin
  picks other H.264 encoding formats, for example.

## How to check

Log how long each `vaEndPicture` takes. Multiply by the frames per second of all streams together. Near
one second of waiting per second of video, the lock is full.

In Discord, the log of a frozen stream says `Too many frames backed up in the decoder`, although the
decoder itself keeps up.

## Details

Each 1080p60 stream was decoded in one FFmpeg process that made Chromium's calls, with and without one
lock around them. Ten seconds of video should take about ten seconds:

| Streams | One lock | Time in `vaEndPicture` | 10 s of video took |
|---:|---|---:|---:|
| 1 | yes | 8.8 ms | 9.6 s |
| 2 | yes | 8.0 ms | 9.95–10.4 s |
| 3 | yes | 7.4–8.2 ms | 13.8–15.3 s |
| 2 | yes, without the wait | 0.1 ms | 9.6 s |
| 2 and 4 | no | not measured | 9.7–9.9 s |

In Discord a frame took about 13 ms. Two 60 fps streams would need 1.56 s of lock time per second, so
each got about 30 fps and WebRTC then dropped its frames.

## Tested on

- x86 Discord under FEX in xp, which has its own VA-API driver. The freeze was seen in Discord. The
  timings come from FFmpeg.
- With the lock lifted, two and four streams decoded without errors in FFmpeg. Discord's window wasn't
  rechecked in the recorded test.
- Chromium's code was read in October 2026, and again on 24 and 25 December 2026.

## References

- Chromium: [vaapi_wrapper.cc](https://chromium.googlesource.com/chromium/src/+/refs/heads/main/media/gpu/vaapi/vaapi_wrapper.cc) (`IsThreadSafeDriver`) lets only Intel's iHD and
  Mesa's Gallium drivers run without the lock.
- Chromium: [the block for older Mesa drivers](https://github.com/chromium/chromium/commit/1a2701211fa4), 17 December 2026.

**Also searched as:** Electron
