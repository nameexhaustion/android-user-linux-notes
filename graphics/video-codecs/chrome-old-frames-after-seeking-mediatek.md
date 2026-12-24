---
devices: [LDY-AN00]
component: VA-API driver over a MediaTek decoder, with Chrome
status: workaround-tested
---

# Chrome flashes between old and new scenes after seeking in a video

📱 Honor LDY-AN00 · Android 17 · MediaTek MT6993 · Mali-G1-Ultra

- **Symptom:** after a seek in YouTube, the picture alternates between the old and the new position for
  seconds.
- **Cause:** Chrome submits pictures faster than the decoder takes them and never waits for a frame.
  Surfaces are reused before their new picture is ready, so the old one is drawn.
- **Fix:** in the video driver: hold back submission while more than a few pictures needed for display
  are still waiting for the decoder. A longer GPU wait only turns the flashes into freezes.

![Numbered frames after a seek. Before the fix, frames 2 and 4 show the old scene. After the fix, all show the new one.](assets/browser-seek-old-frames.svg)

*Illustration. The scenes are invented, and the exact order of the frames was not captured.*

## What to do

In a VA-API driver, make `vaEndPicture` wait while the decoder is behind. xp waits while more than four
wanted pictures have not yet reached the decoder, for at most 500 ms. Apply it to clients that never
call `vaSyncSurface`, and count only pictures that will be shown: after a seek, most of those submitted
are needed only for decoding.

Wake the waiting thread when the count falls, not on a timer.

## How to check

Log how many submitted pictures the decoder has not yet taken. On the affected path this grew to about
900 in one run and 12,000 in another. If it stays small, look for a different cause.

## Details

The decoder delivered about 45 pictures a second in two runs, while Chrome submitted 60 to 100. After
a seek, Chrome submitted everything from the previous key frame to the target, 100 to 300 pictures in
under a second. xp's Vulkan layer then waited 100 ms for a surface, gave up and drew what it held. Of 468 such
timeouts in one run, all but one frame did arrive later, most of them 0.1 to 0.5 s late.

Raising that wait to 1.5 s gave fewer flashes and severe freezes, because each wait blocks Chrome's
whole GPU process. Turning off zero-copy output did not help.

With submission held back, a manual retest with a 60 fps 4K HDR video showed no flashing. The log
still had about one timed-out wait per seek, on the first frame after it, so a single stale frame
remains possible.

## Tested on

- Chrome for Linux on the LDY-AN00, with AV1 1920 × 1080 ten-bit at 60 fps for the measurements.
- ▤ Lenovo TB522FU, with a Qualcomm decoder, did not show the fault.
- The retest used the first version, which woke on a timer. The version that wakes on progress has
  only been tested off the device.
- Four pictures was the only limit tried.

**Also searched as:** stale frames · c2.mtk
