---
devices: [PKM110]
component: Arm's Mali Vulkan driver r44p1 (sampling MediaTek's P010 frames)
status: workaround-tested
---

# Ten-bit video differs slightly from software decoding on Mali-G615

📱 OPPO PKM110 · Android 16 · Dimensity 8350 · Mali-G615 MC6, Arm driver r44p1

- **Symptom:** ten-bit HEVC, VP9 and AV1 frames that were decoded in hardware and copied by a shader
  come out up to three code values too high.
- **Cause:** the driver appears to scale ten-bit samples by 1020 instead of 1023. The exact arithmetic
  is unknown.
- **Fix:** in the shader: multiply the sample by 1020 on this driver, and by 1023 on Arm r54p1.

## What to do

When a shader turns a normalized sample back into a ten-bit code, choose the scale by driver version.
xp uses 1020 on Arm drivers before r54 and 1023 from r54 on.

Treat r54 as a working cutoff. On a driver not listed below, compare the same decoded frames at both
scales with software decoding. The buffer format can't decide it: `0x7f000030` is the same on both
tested phones.

## How to check

Decode a ten-bit clip in hardware and in software and compare
[FFmpeg's frame checksums](https://ffmpeg.org/ffmpeg-formats.html#framemd5). If they differ, repeat with
frames copied by the CPU instead of sampled on the GPU. Matching checksums then point to the sampling.

## Details

[P010](https://docs.kernel.org/userspace-api/media/v4l/pixfmt-yuv-planar.html) stores ten significant
bits in each 16-bit component.

| Software code | GPU, scale 1023 | GPU, scale 1020 |
|---:|---:|---:|
| 92 | 92 | 92 |
| 281 | 282 | 281 |
| 846 | 849 | 846 |

A plain division by 1020 predicts 848 for the last row, not 849, so the model is only approximate.

The clips were 60 frames at 1080p in HEVC Main 10, VP9 profile 2 and ten-bit AV1. With 1023, all three
differed from software. With 1020, all three matched exactly, and an eight-bit H.264 control still
passed.

## Tested on

- 📱 PKM110: MediaTek's decoder through VA-API.
- 📱 Honor LDY-AN00 (Mali-G1-Ultra, r54p1): needs 1023. With 1020, samples came out one code too low.
- Drivers between r44p1 and r54p1 were not tested.

**Also searched as:** 10-bit
