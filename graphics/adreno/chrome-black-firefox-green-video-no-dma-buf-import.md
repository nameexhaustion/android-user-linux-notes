---
devices: [TB710FU]
component: Qualcomm's proprietary Vulkan driver, dma-buf import
status: workaround-tested
---

# Chrome turns black and Firefox video turns green on Qualcomm's Vulkan driver

▤ Lenovo TB710FU · Android 16 · Snapdragon 8 Gen 3 · Adreno 750

- **Symptom:** when a hardware-decoded video starts, Chrome's whole window goes black. In Firefox the
  page stays and only the video is solid green.
- **Cause:** both browsers decode the video but can't pass it to the GPU, because Qualcomm's driver
  doesn't offer the Vulkan extensions for importing Linux dma-bufs.
- **Fix:** in a layer above the driver: import each frame as an Android `AHardwareBuffer` instead.
  - **Workarounds for users:** use Turnip, Mesa's driver for Adreno, which displays the video.

![With Qualcomm's driver Chrome's whole window is black, and Firefox shows its page with a solid green video. With Turnip both show the video.](assets/qualcomm-browser-video-import.svg)

*Illustration. The page and the shade of green are invented.*

## What to do

To stay on Qualcomm's driver, the layer between Mesa Zink and the driver has to supply the import:

1. Look up the `AHardwareBuffer` behind the dma-buf, for decoder output as well as for window buffers.
2. Accept a whole `NV12` image, and also single planes (`R8` and `R8G8`, or `R16` and `R16G16` for ten
   bits). Firefox imports the planes one at a time.
3. Pad each row to 64 bytes, which the driver assumes and can't be told otherwise.

xp does this. Both browsers then played 1080p H.264, HEVC, VP9 and AV1, 4K H.264 and ten-bit HEVC
without copying frames, and dropped about as many frames as with Turnip.

## How to check

Run `vulkaninfo` and look for `VK_EXT_external_memory_dma_buf` and
`VK_EXT_image_drm_format_modifier`. If they are missing, compare the same video on Turnip. In Firefox,
the failed import appears as `EGL_BAD_ALLOC`.

If only some videos on a page are green, see
[decoder sessions](../video-codecs/firefox-video-green-hardware-decoder-sessions.md).

## Tested on

- Chrome and Firefox for Linux on the TB710FU. The missing extensions were also confirmed on ▤ Honor
  YLE-W09 with driver 512.842.

**Also searched as:** black window
