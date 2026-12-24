---
component: Mozilla's firefox package on an Ubuntu without FFmpeg's libraries
status: workaround-tested
---

# Firefox plays WebM but every MP4 fails with `NS_ERROR_DOM_MEDIA_METADATA_ERR`

Linux in a container or a small install · seen on Ubuntu 26.04 (ARM64) with Firefox 157

- **Symptom:** H.264 and HEVC videos in MP4 files don't load. VP9 and AV1 videos play.
- **Cause:** Firefox decodes VP9 and AV1 with its own library, but needs the system's `libavcodec` for H.264 and HEVC.
  Mozilla's `firefox` package doesn't ask for it, so a small install may not have it.
- **Fix:** in the system image or container: include FFmpeg's `libavcodec`.
  - **Workarounds for users:** install it, then restart Firefox.

## What to do

On Ubuntu 26.04:

```sh
sudo apt install libavcodec62
```

It brought 29 packages, 27 MB to download and 66 MB installed. The number in the name changes with FFmpeg's version:
`apt search libavcodec` shows yours.

## How to check

`ldconfig -p | grep libavcodec` prints nothing when the library is missing.

If MP4 files then play for a few seconds in hardware and go on in software, see
[Firefox's hardware video stops with SIGILL](../../graphics/mesa/llvmpipe-sigill-without-sve.md).

## Tested on

- Mozilla's Firefox 157 on Ubuntu 26.04 in xp, on a Lenovo TB710FU, 5 October 2026. Before, every MP4 failed. With the
  library, H.264 and HEVC played.
- Other distributions, and Firefox as a snap or Flatpak, were not tested.

**Also searched as:** ffvpx · No video with supported format
