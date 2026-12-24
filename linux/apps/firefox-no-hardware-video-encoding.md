---
devices: [TB710FU, PKM110]
component: Firefox for Linux, video encoding
status: observed
---

# Firefox for Linux doesn't use the hardware video encoder

▤ Lenovo TB710FU · Android 16 · Snapdragon 8 Gen 3<br>
📱 OPPO PKM110 · Android 16 (ColorOS 16) · Dimensity 8350

- **Symptom:** video calls and pages that use WebCodecs encode on the CPU in Firefox, although `vainfo` lists an encoder
  and Chrome uses it. WebCodecs reports `prefer-hardware` as unsupported, with "No support in tab process".
- **Cause:** Firefox has no VA-API encoding yet. Mozilla's
  [bug 1658900](https://bugzilla.mozilla.org/show_bug.cgi?id=1658900) tracks it. It was still open on 23 December 2026,
  with a patch attached in September.
- **Fix:** none known. A video driver can't change it.
  - **Workarounds for users:** use Chrome where the CPU load or heat of a call matters.

## Details

Firefox Nightly turns on `media.use-remote-encoder.video.platform`. With that setting, Firefox said that hardware was
supported and still used the CPU. It takes the first encoder in FFmpeg's library that is marked as hardware. Here that
was `h264_nvenc`, for NVIDIA cards. It failed to open, and Firefox went on with `libx264`.

So don't trust the page's answer: look at the CPU load or at the driver's log.

On a computer with an NVIDIA card the first choice may work. That wasn't tested.

## Tested on

- Firefox 157 on Ubuntu 26.04 (ARM64), 5 October 2026. Chrome encoded H.264 in hardware on both devices.
- Read in the source on 23 December 2026: neither Firefox 162 nor the development branch sets up the hardware device
  that VA-API encoders need. Neither was run.

## References

- Firefox:
  [`FFmpegDataEncoder.cpp`](https://github.com/mozilla-firefox/firefox/blob/main/dom/media/platforms/ffmpeg/FFmpegDataEncoder.cpp),
  `FindHardwareEncoder`

**Also searched as:** WebRTC · FFmpegVideoEncoder
