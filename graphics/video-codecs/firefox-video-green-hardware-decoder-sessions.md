---
devices: [YLE-W09, TB710FU]
component: Firefox hardware video decoding on a Qualcomm decoder
status: workaround-tested
---

# Some videos on a page turn solid green in Firefox with hardware decoding

▤ Honor YLE-W09 · Android 16 · Snapdragon 8 Gen 5 · Adreno 829, driver 512.842<br>
▤ Lenovo TB710FU · only [every video green in Firefox's sandbox](#how-to-check)

- **Symptom:** on a page with several H.264 videos, some of those further down are solid green.
  Playing a green one again sometimes brings the picture back.
- **Cause:** Firefox could not import the decoded picture. Three faults led there: the decoder refused
  more sessions, a frame's memory was freed while Firefox still showed it, and narrow videos had the
  wrong row spacing.
- **Fix:** in the video driver: report a refused session at once, keep exported frames alive while
  anyone holds them, and use the row spacing the GPU expects.
  - **Workarounds for users:** set `media.hardware-video-decoding.enabled` to `false` in `about:config`.

![On a page of four videos, one lower down is solid green with hardware decoding. With it off, all four play.](assets/firefox-green-lower-video.svg)

*Illustration. The page and the shade of green are invented.*

## What to do

**In the video driver** behind Firefox:

1. **Report a refused session at once.** When the codec refuses or loses a session, fail every later
   call on it, so that the browser can fall back instead of feeding a dead decoder.
2. **Keep exported frames alive while anyone holds them.** Firefox destroys a decoder when a clip loops
   or scrolls away, but goes on showing its last frame and imports it again.
3. **Use the row spacing the GPU expects.** Adreno wants rows padded to 64 bytes. Find the GPU in a way
   that works inside Firefox's sandbox, which hides `/dev/kgsl-3d0`.

**As a user,** turn off hardware decoding, which removed the green.

## How to check

| What you see | Which fault |
|---|---|
| The codec reports an I/O error, or frames never arrive, with many videos live | Too many sessions |
| Decoding works, but the import fails after the decoder is closed | Frame memory freed too early |
| Only videos whose width isn't a multiple of 128 are green, each time | Row spacing |

A video that is green or a window that is black from the first frame, with a single video, points to
[missing buffer import on Qualcomm's driver](../adreno/chrome-black-firefox-green-video-no-dma-buf-import.md).

If every hardware-decoded video is green, also with one on the page, the driver may have no memory it can share.
Firefox's sandbox for decoding lets a VA-API driver open the render node in `/dev/dri`, but not `/dev/dma_heap`. It
allows `/dev/udmabuf` only for Vulkan video. A driver that takes its buffers from those two falls back to ordinary
memory, which the compositor can't import.

xp allocates on the render node instead, with `DRM_IOCTL_MODE_CREATE_DUMB`. That works only because xp's node is
emulated: a real render node refuses this request.

## Details

The page had six looping, muted clips from 1080p to 4K. With six to eight decoders live, several of
them 4K, the codec refused new sessions and some running ones stalled. A session's surfaces started
black, so the green came from the failed import and not from the surface.

Fixing that alone left green videos. An exported surface could be imported while its decoder lived,
and failed once the decoder was destroyed, although the client still held its file descriptor. After
both fixes, clips of 752 × 1632 and 800 × 544 were still green: the driver's rows for 800 pixels were
832 bytes long, and the frame had 896.

With all three fixes the page showed no green, and the logs had no failed import.

## Tested on

- Firefox Developer Edition 160.0b1 was affected. Stable Firefox 158 played the page, for an unknown
  reason.
- The final run used the page's smaller mobile clips. It never reached the session limit and did not
  include the 1080p to 4K clips, so the first fix was not exercised in Firefox.
- The codec's exact session limit is unknown.
- The sandbox's effect on buffers was seen on a Lenovo TB710FU with one H.264 1080p clip, 30 September 2026. The
  video was green, and right with the sandbox turned off or with buffers from the render node. Firefox 157's rules were
  read in its source.

**Also searched as:** green video · MediaCodec · `EGL_BAD_ALLOC` · c2.qti · RDD sandbox
