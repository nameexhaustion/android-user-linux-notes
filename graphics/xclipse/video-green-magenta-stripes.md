---
devices: [SM-S731B]
component: Samsung's Xclipse Vulkan driver (importing video planes)
status: workaround-tested
---

# Green and magenta stripes in Chrome and Firefox video on Xclipse 940

📱 Samsung SM-S731B (Galaxy S25 FE) · Xclipse 940, driver SPAL 25.3.3

- **Symptom:** hardware-decoded video shows green and magenta stripes with vertical bands. Some clips
  are mostly green.
- **Cause:** the driver ignores where a plane starts inside a shared buffer and how far apart its rows
  are. The colour plane is therefore read from the brightness data.
- **Fix:** in the video driver: give each plane its own buffer, with rows padded to 256 bytes.
  - **Workarounds for users:** turn off hardware video decoding (not tested against this fault).

![Two browser windows playing colour bars. On the left every bar is a shade of green or magenta. On the right the bars have their own colours.](assets/xclipse-chrome-video.svg)

*Illustration with invented colour bars. The wrong colours are calculated by reading the colour plane from
the start of the brightness data, for a 1280 × 720 frame.*

## What to do

- **In a video driver,** export brightness and colour as two buffers that each start at byte zero. Make
  each row a multiple of 256 bytes. xp does this on Samsung's driver.
- **With one shared buffer,** a layer can move the plane's offset from the image layout into the memory
  binding. Apply it only once, and check that the padded rows still fit after it. This stopped working
  with Mesa 26.2, where the driver asks for dedicated memory, which must be bound at zero. The result
  is [white video](chrome-white-video-mesa-26-2.md).
- **As a user,** play the video with software decoding, for example by starting Chrome with
  `--disable-accelerated-video-decode`. That avoids the import, but wasn't tested against this fault.

## How to check

Compare [FFmpeg checksums](https://ffmpeg.org/ffmpeg-formats.html#framemd5) of the hardware-decoded
frames with software decoding. If they match and the browser still shows stripes, the import is at
fault, not the decoder.

Then import a frame with a different gradient in each channel, and count the samples that are wrong. A
solid colour can't show a wrong offset or row length.

| 854 × 480 frame | Wrong Y | Wrong U | Wrong V |
|---|---:|---:|---:|
| Original import | 0 | 404,292 | 406,080 |
| Offset moved, 896 bytes per row | 357,975 | 376,248 | 358,680 |
| Offset moved, 1,024 bytes per row | 0 | 0 | 0 |

A black video, with EGL image creation failing with `0x3003`, means that the buffer is too small for the
padded rows.

## Details

In [NV12](https://docs.kernel.org/userspace-api/media/v4l/pixfmt-yuv-planar.html), one plane holds
brightness (Y) and a second holds pairs of colour values (U and V). The browsers import each plane
separately through EGL and Mesa Zink. The
[EGL extension](https://registry.khronos.org/EGL/extensions/EXT/EGL_EXT_image_dma_buf_import.txt) and
[Vulkan](https://docs.vulkan.org/refpages/latest/refpages/source/VkImageDrmFormatModifierExplicitCreateInfoEXT.html)
both let the importer state each plane's offset and row length. This driver read from offset zero and
used the visible width rounded up to 256 bytes.

Decoded frames matched software at 854 × 480, 864 × 480 and 1280 × 720.

**To reproduce the first row of the table** without the device:

1. Use 480 brightness rows of 1,024 bytes, then 240 colour rows from byte 491,520. Count from zero and
   round each division down.
2. In the 854 visible columns, set Y to 16 plus 219 × column ÷ 854.
3. In each of the 427 pairs of a colour row, set U to 64 plus 128 × row ÷ 240, and V to 192 minus
   128 × pair ÷ 427. Each pair covers two by two pixels.
4. Read the colour plane from byte zero and count, over all output pixels, the differences greater than
   one.

The second row of the table comes from a separate test on the device.

## Tested on

- 📱 SM-S731B. Chrome 158 showed AV1 correctly at 854 × 480 and 1280 × 720 with the offset moved and the
  rows padded, on Mesa 26.0.8.
- Two separate buffers were tested later with Chrome 159 on Mesa 26.2.4.
- Firefox showed the stripes too, but fell back to software decoding in the retest, so the fix is
  unverified there.
- For ten-bit video, a moving clip read back correctly from two buffers. Neither browser was checked.

**Also searched as:** Samsung SPAL 25.3.3 · dma-buf · green video · row pitch
