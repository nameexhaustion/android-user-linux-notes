---
devices: [PKM110]
component: MediaTek H.264 encoder (c2.mtk.avc.encoder) behind a VA-API driver
status: workaround-tested
---

# Chrome for Linux doesn't use the hardware H.264 encoder on a MediaTek phone

📱 OPPO PKM110 · Android 16 (ColorOS 16) · Dimensity 8350

- **Symptom:** Chrome encodes video for calls and screen sharing on the CPU, although the phone has a hardware
  encoder and the VA-API driver offers it.
- **Cause:** MediaTek's H.264 encoder lists only a variable bitrate (VBR). Chrome for Linux on ARM asks a VA-API
  driver for a constant one (CBR) and passes over a driver without it.
- **Fix:** in the VA-API driver: offer CBR, and run the encoder in VBR mode at the full bitrate with a higher
  limit on compression.

## What to do

This is for a VA-API driver that passes the work on to Android's MediaCodec:

1. Report `VA_RC_CBR` for H.264, and open the encoder with `BITRATE_MODE_VBR` at the bitrate Chrome asks for.
2. Set `video-qp-max` to 51. With the default limit, the encoder can't compress hard enough to keep to a low
   bitrate.
3. Leave `operating-rate` unset.

In Chrome, turn on hardware encoding with `--enable-features=AcceleratedVideoEncoder`. A page that uses WebCodecs
also has to ask for `bitrateMode: "constant"`. The default, `"variable"`, was refused.

## How to check

`vainfo` lists what the VA-API driver offers, and `vainfo -a` adds the rate control modes. On Android,
`MediaCodecInfo.EncoderCapabilities.isBitrateModeSupported()` tells which modes an encoder has. This phone's HEVC
encoder has both.

`chrome://webrtc-internals` names the encoder used in a call.

## Details

| Setting | Result |
|---|---|
| Default compression limit, about QP 40 | 9 Mbit/s where 3.1 was asked for |
| `video-qp-max` 51 | Within about 15% of the target, and a new bitrate took hold within 15 frames |
| The same with a very hard test pattern | Still about twice the target |
| Constant quality mode | The encoder refuses the configuration |
| `operating-rate` 240, waiting for each frame | 225 of 300 frames stalled, 5.9 frames per second in all |

With the changes, Chrome's WebCodecs encoded 720p and 1080p in hardware. A WebRTC call sent 1280 × 720 at 26 frames
per second and 834 kbit/s. The call also needed a Mesa fix for sharing linear buffers with Arm's driver.
Pictures smaller than 321 × 241 are encoded on the CPU.

Chromium's source has VBR for VA-API, but behind a feature named `ChromeOSHWVBREncoding`.

## Tested on

- PKM110, October 2026, with the VA-API driver of xp.
- That Chrome passes over a driver with only VBR was read in its source, not tried. The source was read
  again on 22 December 2026.
- Other MediaTek chips weren't checked. Their encoders may list other modes.

## References

- Chromium: [vaapi_wrapper.cc](https://chromium.googlesource.com/chromium/src/+/refs/heads/main/media/gpu/vaapi/vaapi_wrapper.cc)
  and [vaapi_video_encode_accelerator.cc](https://chromium.googlesource.com/chromium/src/+/refs/heads/main/media/gpu/vaapi/vaapi_video_encode_accelerator.cc)
- Android: [bitrate modes of an encoder](https://developer.android.com/reference/android/media/MediaCodecInfo.EncoderCapabilities)
- Chromium: [media_switches.cc](https://chromium.googlesource.com/chromium/src/+/refs/heads/main/media/base/media_switches.cc) (`kChromeOSHWVBREncoding`) turns variable bitrate
  on by default only for x86.
