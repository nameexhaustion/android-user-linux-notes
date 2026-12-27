---
devices: [TB522FU]
component: Qualcomm HEVC encoder (c2.qti.hevc.encoder)
status: reproduced
---

# Qualcomm's HEVC encoder accepts a long-term reference request but leaves it out at variable bitrate

▤ Lenovo TB522FU · Snapdragon 8 Elite

- **Symptom:** an app asks the encoder to mark a picture as a long-term reference. Much later it asks
  the encoder to use that picture. Both calls return without error, but at variable bitrate (VBR)
  the stream contains no long-term reference. At constant bitrate (CBR) the same requests worked.
- **Cause:** unknown.
- **Fix:** none known for VBR. If the app needs a fresh picture, an ordinary key frame request worked
  in both modes.

## How to check

Check the stream itself. With FFmpeg's `trace_headers` filter, look for
`long_term_ref_pics_present_flag` in the HEVC sequence parameter set. At VBR it was 0 in all 34
copies of the header across eight runs. In both CBR runs with the two requests, the encoded picture
named picture zero as its long-term reference.

The test set `vendor.qti-ext-enc-ltr-count.num-ltr-frames` to 1, then used
`MediaCodec.setParameters` before drawing these input frames, counting from zero.

| Input frame | Key | Value |
|---|---|---|
| 2 | `vendor.qti-ext-enc-ltr.mark-frame` | 0 |
| 43 | `vendor.qti-ext-enc-ltr.use-frame` | 1 |

The encoder skipped some inputs. At CBR the pictures that used the reference came out at positions
41 and 42 in the two runs.

## Does it recover from a gap?

In the two CBR runs that used a long-term reference, the test removed the pictures between
the first and the one that referred back to it.
FFmpeg reported a missing reference and decoded only the first picture. With the full files it
decoded 49 and 50 pictures. No Android decoder was tested.

## Tested on

- TB522FU, 25 December 2026, 2416 × 1616 at 60 Hz, 28 Mbps, 52 input frames per run.
- Two runs per bitrate mode with no request, with the mark alone, with both requests and with
  `request-sync` in place of the second request.
- The gap was made by omitting pictures from a file. Network packet loss wasn't tested.

**Also searched as:** H.265
