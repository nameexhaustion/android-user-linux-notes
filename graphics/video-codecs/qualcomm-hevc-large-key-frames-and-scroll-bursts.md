---
devices: [TB522FU]
component: Qualcomm HEVC encoder (c2.qti.hevc.encoder)
status: reproduced
---

# Qualcomm's HEVC encoder produces large key frames and bursts at the start of a scroll

▤ Lenovo TB522FU · Snapdragon 8 Elite

- **Symptom:** the first key frame alone would take 1.92 seconds to send at the target rate of
  2 Mbps. A fast scroll also produced a burst even when the target stayed at 9 Mbps.
- **Cause:** a variable bitrate target sets no size limit on any one frame. These results don't
  establish a driver fault.
- **Fix:** in the sending app, allow for bursts: excess bytes have to queue. To size them, compare
  the bytes encoded for the first three draws of a scroll at 60 Hz with what the link can send in
  50 ms.

## How to check

Record the size of the first key frame and of each key frame the app asks for later. Count the
bytes from the first three draws of a fast scroll at 60 Hz. Keep the target bitrate unchanged in
one run to see whether scrolling alone produces a burst.

A 9 Mbps link can carry 56,250 bytes in 50 ms before overhead. With the target steady at 9 Mbps,
the first three draws alone took about 481,000 bytes in one run and 580,000 in the other.

## Details

**A non-key frame can be bigger than the first key frame.** Both runs used 2416 × 1616 at
60 Hz with a target of 2 Mbps. The calculated times assume a steady 2 Mbps link with no other
traffic or overhead.

| Frame | Run | Bytes | Ideal send time |
|---|---|---:|---:|
| First key frame | Both | 479,886 | 1.92 s |
| Largest non-key frame | 1 | 531,459 | 2.13 s |
| Largest non-key frame | 2 | 673,984 | 2.70 s |

Halving the frame rate left the first key frame the same size.
Reducing the picture to 1600 × 1072 at 60 Hz brought it down to 270,001 bytes, but the decoded
edges lost contrast.

**Requested key frame.** In a separate test the app requested 120 fps. It raised the target from
28.11 to 56.221 Mbps when it asked for a key frame after scrolling. It restored the old rate as
soon as the key frame arrived. With no minimum quantization parameter (QP) set, that frame took
1,401,958 bytes in two runs and 1,472,223 in another two.

**Start of a fast scroll.** At 60 Hz the app asked for 9 Mbps just as the page started moving.
The test matched encoded bytes to input draws by timestamp. The rates use the nominal time for
those draws at 60 Hz.

| Target before and after the request | First 3 input draws (50 ms), two runs | Next 37 input draws, same runs |
|---|---|---|
| 28 to 9 Mbps | 154.8 and 147.4 Mbps | 10.0 and 10.0 Mbps |
| 9 to 9 Mbps | 77.0 and 92.8 Mbps | 6.2 and 5.6 Mbps |

![In both runs each of the first three draws produced about 148 to 211 kB. Each of the next nine produced less than 25 kB.](assets/hevc-scroll-burst.svg)

*With the target unchanged at 9 Mbps, the first three draws (50 ms at 60 Hz) produced
481 kB in one run and 580 kB in the other. One kB is 1,000 bytes.*

**The old rate still showed after a cut.** To check the rate cut separately, the app repeated
the test with the request ten frames into the scroll. Over the last 40 of the 280 frames that
followed, the runs that started at 28 Mbps still produced 16.7% more data on average than those
that started at 9 Mbps.

## Tested on

- TB522FU, 25 December 2026, synthetic pages encoded locally at 2416 × 1616 unless noted.
  The tests measured encoder output. They didn't measure network delay.

## See also

- [Text still loses detail after the app asks to reset the minimum QP](qualcomm-hevc-text-detail-after-qp-reset.md).

**Also searched as:** MediaCodec · H.265 · VBR · bitrate overshoot · keyframe · screen sharing
