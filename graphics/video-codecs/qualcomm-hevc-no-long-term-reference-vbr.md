---
devices: [TB522FU]
component: Qualcomm HEVC encoder (c2.qti.hevc.encoder)
status: reproduced
---

# Qualcomm's HEVC encoder accepts a long-term reference request but leaves it out at variable bitrate

▤ Lenovo TB522FU · Snapdragon 8 Elite

- **Symptom:** ask the encoder to save a picture and refer back to it much later. Both
  calls succeed. At variable bitrate (VBR) the stream has no long-term reference. At constant
  bitrate (CBR) the later picture refers to the first, but FFmpeg still stops after the first
  picture if you cut out the pictures in between.
- **Cause:** why the encoder ignores the requests at VBR is unknown. At CBR the later picture
  also lists its immediate predecessor, marked unused. With that picture cut out, FFmpeg reports
  it missing while building the list of reference pictures.
- **Fix:** none known for the missing reference at VBR. If you need a picture that can be decoded
  on its own, request a key frame. The encoder supplied one in both modes.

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

Not in FFmpeg. The test kept picture zero and resumed the file at the picture that referred back to it. In one CBR run
that was picture 41 and FFmpeg reported picture 40 missing. In the other it was picture 42 and FFmpeg reported picture
41 missing. It decoded just picture zero in each file, compared with 49 and 50 pictures in the full files. No Android
decoder was tested.

## Tested on

- TB522FU, 25 December 2026, 2416 × 1616 at 60 Hz, 28 Mbps, 52 input frames per run.
- Two runs per bitrate mode with no request, with the mark alone, with both requests and with
  `request-sync` in place of the second request.
- The gap was made by omitting pictures from a file. Network packet loss wasn't tested.

**Also searched as:** H.265
