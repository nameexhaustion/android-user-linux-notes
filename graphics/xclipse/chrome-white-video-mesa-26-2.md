---
devices: [SM-S731B]
component: Mesa Zink on Samsung's Xclipse Vulkan driver
status: workaround-tested
---

# White video and thumbnails in Chrome on Xclipse 940 with Mesa 26.2

📱 Samsung SM-S731B · Android 17 · Xclipse 940, driver SPAL 25.3.3

- **Symptom:** on YouTube the player stays white and the recommendation thumbnails flash white, while
  the toolbar and the desktop around Chrome stay steady.
- **Cause:** the video's colour plane can't be imported. Samsung's driver requires that image to have
  its own memory, bound at byte zero, but the colour plane starts further into the shared buffer. xp's Vulkan layer, which sits
  above the driver, therefore refuses the image. Without such a layer, expect [stripes](video-green-magenta-stripes.md) instead.
- **Fix:** in the video driver: write brightness and colour to two separate buffers, each starting at
  byte zero.
  - **Workarounds for users:** in xp, run Chrome with Mesa 26.0.8, which also plays the video. That relies on xp's layer.

![Nine frames of a video page. In frames 1 to 6 the video is white, and the thumbnails show only in frames 1 and 4. With two buffers, frames 7 to 9 show everything.](assets/xclipse-white-video.svg)

*Illustration of the recorded order: one frame with thumbnails, then about two without. The page and its
pictures are invented. The recorded check with two buffers covered the video, not the thumbnails.*

## What to do

- **In a video driver,** allocate the two planes separately on this GPU and export them as two objects.
  xp has the GPU write both directly, which avoids a copy by the CPU.
- **As a user of xp,** run Chrome with Mesa 26.0.8 if you can choose the version. It works because xp's layer moves the plane's
  offset into the memory binding. Without that, the driver ignores the offset.

## How to check

Look for failed EGL image creation in Chrome's log, and for
`VK_ERROR_INVALID_DRM_FORMAT_MODIFIER_PLANE_LAYOUT_EXT` from Zink. The error comes from
xp's layer: the driver by itself accepts the offset and ignores it. Import the two planes one at a time:
brightness succeeds and colour fails.

If the imports succeed and the picture has green or magenta bands, the colour plane is being read from
the wrong place, which is [another fault](video-green-magenta-stripes.md).

## Details

In a recording of the fault, the video was white throughout. The thumbnails showed for 30 to 50 ms and
were gone for about 65 ms, a cycle of about 100 ms that later became less regular. When they showed,
the page below the player also sat slightly lower.

In 5.4 seconds of playback, Zink reported 162 failed images and Chrome 163.

Mesa 26.0.8 created the image with both the dma-buf and the opaque file-descriptor handle types, and
the driver then did not ask for dedicated memory. Mesa 26.2.4 requests dma-buf alone, and it does.
Restoring the old combination made the import succeed on 26.2.4. The driver reports each handle type as
compatible only with itself, though, so that falls outside what
[Vulkan allows](https://docs.vulkan.org/refpages/latest/refpages/source/VkImageCreateInfo.html).

| Chrome on the extended display | Result |
|---|---|
| Local clip, Mesa 26.0.8 | All four reference bands in 241 of 241 samples |
| Local clip, Mesa 26.2.4, one shared buffer | No bands, picture black, in 241 of 241 samples |
| Local clip, Mesa 26.2.4, two buffers written by the GPU | All four bands in 420 of 420 samples |
| The original YouTube clip, two buffers | No black flash in 420 samples, picture moving |

A single buffer can work for a reader that knows the full layout. A Vulkan test imported the whole
buffer at byte zero, with its padded height of 1,088 rows, and read every visible sample correctly.
Chrome's one-plane imports don't carry that height.

## Tested on

- Chrome 159 for Linux on the SM-S731B's extended display.
- The same import succeeded with both Mesa versions on ▤ Lenovo TB336FU (Mali-G57), 📱 OPPO CPH2343
  (Turnip, Adreno 619) and ▤ Honor YLE-W09 (Adreno 829, Qualcomm's driver and Turnip). That test
  created the images without reading their pixels.

## References

- Mesa: [commit 9ff0cd7b](https://gitlab.freedesktop.org/mesa/mesa/-/commit/9ff0cd7b4dc9), 22 May 2026, combines the handle types only if the driver
  calls them compatible ([merge request 40212](https://gitlab.freedesktop.org/mesa/mesa/-/merge_requests/40212)). By its description, this is the
  change between 26.0.8 and 26.2.4 described above. It doesn't mention Xclipse or white video.

**Also searched as:** dedicated allocation
