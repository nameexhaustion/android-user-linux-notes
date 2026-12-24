---
devices: [TB710FU]
component: VA-API drivers used by Chrome, AV1 hidden frames
status: workaround-tested
---

# AV1 video in Chrome jumps back and forth through the clip with a VA-API driver

▤ Lenovo TB710FU · Android 16 · Snapdragon 8 Gen 3 · Chrome for Linux

- **Symptom:** an AV1 video flashes between moments of the clip far apart from each other. Each picture is
  intact, but shown at the wrong time.
- **Cause:** Chrome never asks the driver whether a picture is finished. This driver waited for that question
  before it decoded frames that AV1 stores hidden and shows later, so Chrome showed the old contents of the
  buffer.
- **Fix:** in the VA-API driver: produce a hidden frame as soon as it is decoded.
  - **Workarounds for users:** play the video without hardware decoding, or in Firefox; both were in order.

![Eight numbered frames of a balloon that drifts to the right and sinks while the sun sets. Before the fix the video jumps far ahead to a moonlit night in frame 2 and far back to a blue afternoon sky in frame 4, while the player's progress bar moves evenly. After the fix the sun and the balloon go down steadily.](assets/vaapi-av1-frames-out-of-order.svg)

*Illustration. The scene and the order of the frames are invented.*

## What to do

**In a VA-API driver** that sits on another decoder and gets its pictures later, as this one does on Android's
MediaCodec:

1. Don't rely on `vaSyncSurface` or `vaQuerySurfaceStatus`. In a 25-second trace Chrome called neither. FFmpeg does
   sync, so tests with FFmpeg pass.
2. When an AV1 frame is hidden but has `showable_frame` set, ask the decoder to output it right after it is
   decoded. The stream's later `show_existing_frame` never reaches the driver.
3. Leave out hidden key frames. Showing one refreshes every reference slot and would change the decoding of what
   follows.
4. When a surface is reused, mark it unfinished again in `vaEndPicture`. A frame of the old picture can arrive
   between `vaBeginPicture` and `vaEndPicture` and make it look finished.

Drivers for real hardware don't usually need this: Chrome counts on the kernel to hold back a buffer that is
still being written.

**As a user,** turn off "Hardware-accelerated video decode" in `chrome://flags`, then restart Chrome.

## How to check

Record the screen while you play a clip with a frame number burned into each picture. Read the numbers in order.
Steps other than +1 are the fault. Use a clip with hidden frames: an encode by SVT-AV1 had 145 among 300.

## Details

| 300-frame AV1 clip, 1080p | Steps between shown frames |
|---|---|
| Chrome, before | from −290 to +292 |
| Chrome, after | 280 of 296 were +1; the rest were where the clip loops |
| Chrome, software decoding | the same as after |
| Firefox, before and after | in order |

**A few old frames at the end of a clip or loop** have the same root. In an H.264 clip Chrome showed frames 278,
283 and 278 where the last two belonged. Those two were still waiting in the driver and the decoder, and
nothing told the driver to fetch them. Step 4 fixed one cause of this; at the time of these tests, one to three old frames could
still appear.

VP9 also has hidden frames. libvpx doesn't show them this way, so no fault was seen with it.

If old pictures flash only after you seek, see
[old frames after seeking](../../graphics/video-codecs/chrome-old-frames-after-seeking-mediatek.md). If a live stream jumps
back by a few frames, see [a Discord stream out of order](discord-live-stream-frames-out-of-order.md).

## Tested on

- xp's own VA-API driver, which passes video from Linux programs to Android's Qualcomm decoder. Mesa's drivers and
  Intel's were not tested, and nothing here suggests that they have the fault.
- Chrome's version was not recorded, and current versions were not checked for a sync call.

**Also searched as:** alt-ref · frames out of order · flashing video · stale frames
