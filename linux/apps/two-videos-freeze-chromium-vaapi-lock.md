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
- **Fix:** in the VA-API driver: make it thread safe, then report a vendor string that Chromium
  accepts, or return from `vaEndPicture` without waiting for the frame.

![Numbered frames with two live streams side by side. In the first row both stop after frame 2. In the second row both move on in every frame.](assets/two-streams-freeze.svg)

*Illustration. The scenes and the moment of the freeze are invented. The second row is the intended result, which was not rechecked in Discord.*

## What to do

This matters if you write a VA-API driver for a decoder Mesa doesn't cover, such as Android's
`MediaCodec` or V4L2.

- Chromium's `IsThreadSafeDriver` (in `vaapi_wrapper.cc`) looks for a string that starts with
  `Mesa Gallium driver` or `Intel iHD driver`. The `GlobalVaapiLock` feature flag can't lift the lock for
  any other driver.
- Claim one of those prefixes only if calls on different contexts really are safe at the same time.
- Give the string to Chromium's child processes only. Other programs change their behaviour for Mesa:
  GStreamer's `va` plugin picks other H.264 encoding formats, for example.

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
- Chromium's code was read in October 2026 and not checked since.

## References

- Chromium: [vaapi_wrapper.cc](https://chromium.googlesource.com/chromium/src/+/refs/heads/main/media/gpu/vaapi/vaapi_wrapper.cc) (`IsThreadSafeDriver`) lets only Intel's iHD and
  Mesa's Gallium drivers run without the lock.
