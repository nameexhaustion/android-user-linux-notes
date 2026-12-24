---
devices: [TB336FU]
component: MediaTek HEVC encoder (c2.mtk.hevc.encoder)
status: timing-tested
---

# Shared screen stays blurry after a window closes or a page scrolls on MediaTek's HEVC encoder

▤ Lenovo TB336FU · Android 15 · MediaTek MT6835 · Mali-G57

- **Symptom:** when a window closes or a page scrolls, the newly exposed text stays blurry in the
  shared picture, although the pointer keeps moving smoothly.
- **Cause:** the encoder sometimes spends too few bytes on the new area, and later frames mostly
  update what is still moving, so the blur isn't repaired.
- **Fix:** in the app that encodes the screen: request a key frame while frames are still arriving,
  during or right after a large change. On a still screen the request may wait, because the encoder
  gets no new frame.

![Rows of text are blurred after a window over them closed, while the heading and pointer are sharp. After a key frame all text is sharp.](assets/hevc-remote-text.svg)

*Illustration. The document is invented. The blurred rows are a real HEVC encode given too few bytes,
made with the x265 encoder, not MediaTek's; its strength was chosen by eye.*

## What to do

These steps are for the app that encodes the screen. A viewer can only wait: in the tested app the
picture stayed soft until the next large change or the regular key frame, which came once a minute.

1. Watch the size of the encoded frames. After a large change, wait until about 100 ms have passed
   with only small frames, then ask for a key frame with
   [`PARAMETER_KEY_REQUEST_SYNC_FRAME`](https://developer.android.com/reference/android/media/MediaCodec#PARAMETER_KEY_REQUEST_SYNC_FRAME).
2. If the picture keeps changing for a second, ask once during the motion instead of waiting for it
   to stop.
3. Leave at least 500 ms between requests, and more if they repeat. Each key frame is a burst of
   data, so asking continuously during video or scrolling costs bandwidth.
4. Check the encoded output for a key frame before you count the request as done. The encoder acts
   on it only when it receives another input frame.

## How to check

Log the size of every encoded frame while a window closes over a detailed background, and compare it
with the budget for one frame (bitrate divided by frame rate). With this fault, the change itself
comes out far below the budget and only tiny frames follow it.

## Details

**How small the frames were.** At 1664 × 1040, 90 fps and 18 Mbps, the budget is about 25 KB a
frame. A whole-screen change sometimes came out as a frame of 3–6 KB, followed by frames of 150–550
bytes that carried only the pointer or the text caret. Key frames from the same encoder were
55–130 KB and sharp. The fault is intermittent: in another run, switching apps produced frames of
60–160 KB.

**The encoder doesn't report it.** It accepts `video-encoding-statistics-level`, but the average
quantizer it returns (`video-qp-average`) is always 0. Setting `video-qp-max` changed nothing
measurable.

**Why a still screen is harder.** An encoder fed from a surface gets no new input when nothing moves.
Android can repeat the last frame, but Android 15's
[GraphicBufferSource](https://android.googlesource.com/platform/frameworks/av/+/android-15.0.0_r1/media/module/bqhelper/GraphicBufferSource.cpp#769)
limits how often. With the tested app's settings, the ten repeats at 90 fps can be over in about
0.2 s, so a request made later has to wait for something to move.

**What earlier requests changed.** xp, which can share its screen over adb, adopted the timing
above. Its old timing asked only after the screen had gone quiet. A test scrolled synthetic text
twice per run, with three runs for each timing.

| Key frame during a scroll, ignoring its first 100 ms | Old timing | New timing |
|---|---|---|
| First scroll | none in three runs | after 1,056, 1,083 and 1,084 ms |
| Second scroll | none in three runs | after 2,039 and 2,052 ms; the other run fell behind and missed this scroll |

No further key frame appeared after the final stop in any of the five traces that reached it. The
encoder's repeated frames can be large enough to look like new changes, and they then restart the
100 ms wait.

## Tested on

- ▤ Lenovo Idea Tab TB336FU, Android 15, `c2.mtk.hevc.encoder` on platform `mt6835`. Other MediaTek
  encoders were not tested.
- The scrolling test ran at 1664 × 1040, 90 fps and 9.3 Mbps, over TCP through adb, with the app's
  reactions to queueing and packet loss turned off.
- It measured when key frames arrived, not whether text on a real desktop becomes readable sooner.

## References

- The [scrcpy project](https://github.com/Genymobile/scrcpy) informed the design of xp's screen
  sharing. The blur and the timings come from xp's own tests.

**Also searched as:** cursor · H.265 · request-sync · Dimensity 6300
