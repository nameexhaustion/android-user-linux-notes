---
devices: [TB522FU]
component: Qualcomm HEVC encoder (c2.qti.hevc.encoder)
status: observed
---

# Text still loses detail after an app asks Qualcomm's HEVC encoder to reset the minimum QP

▤ Lenovo TB522FU · Snapdragon 8 Elite

- **Symptom:** after scrolling stops, the edges of decoded digits have less contrast than with the
  encoder's defaults. The app set two minimum quantization parameters (QP) at startup and asked
  the encoder to reset both to zero just after the scroll stopped.
- **Cause:** unknown. A higher minimum QP limits how much fine detail the encoder can keep. The calls
  to reset it returned normally, but there's no evidence that the encoder applied the change.
- **Fix:** in the sending app, leave `video-qp-i-min` and `video-qp-p-min` unset from the start if
  text detail matters.

## How to check

Scroll a page of digits, stop, then compare the edges of the decoded digits with the original.
Keep feeding the encoder after the scroll stops. Try the same page with the encoder's defaults.

## Details

At startup the test set a minimum of 38 for key frames (I) and 32 for predicted frames (P).
Scrolling stopped at input frame 180. At frame 184 the app asked for zero for both minima with
`MediaCodec.setParameters`. It didn't ask for a key frame.

Asking for the reset made next to no difference. The table shows how much of the original contrast remained at the
edges of the digits in frames 260–309.

| Minimum QP | Plain grey background | Textured background |
|---|---:|---:|
| Left unset | 97.2% | 94.1% |
| 38 and 32 throughout | 89.7–90.5% | 83.0–83.2% |
| 38 and 32, then zero requested for both | 89.7–90.9% | 83.0–83.1% |

Each setting ran twice. The ranges cover the two averages, with four or five samples per run.
In a separate test, even minima of 35 and 29 left less contrast than the defaults after scrolling.

**A key frame after the reset request.** In another test the app asked for a key frame at input frame 210
and raised the target to 56.221 Mbps until it arrived. The text still lost detail. On plain grey
the digits kept 87.5–88.0% of their edge contrast after the reset request, against 98.2–98.3% with the
minima left unset. Each setting ran twice.

## Tested on

- TB522FU, 25 December 2026, 2416 × 1616, 120 fps requested, variable bitrate at 28.11 Mbps.
- The test measured synthetic digits decoded locally. It didn't check what a viewer could see on
  a screen or how long the difference lasted beyond the test.

## See also

- [Blurry text after a window closes or a page scrolls on MediaTek](mediatek-hevc-blur.md).
  There the app asked for a key frame while the picture was changing.

**Also searched as:** H.265 · screen sharing
