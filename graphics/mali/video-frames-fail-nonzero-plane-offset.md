---
devices: [PKM110]
component: Arm's Vulkan driver r44p1, VK_EXT_image_drm_format_modifier
status: workaround-tested
---

# Every video frame fails to import on Mali r44p1: VK_ERROR_INVALID_DRM_FORMAT_MODIFIER_PLANE_LAYOUT_EXT

📱 OPPO PKM110 · Android 16 · Mali-G615 MC6, Arm driver r44p1

- **Symptom:** hardware-decoded video loses its frames in Chrome on Mesa Zink. `vkCreateImage` returns
  `VK_ERROR_INVALID_DRM_FORMAT_MODIFIER_PLANE_LAYOUT_EXT`, about 720 times in 25 seconds.
- **Cause:** the driver refuses an image with an explicit modifier unless its first plane starts at offset 0. Zink
  imports the colour half of an NV12 frame as an image of its own, which starts after the brightness half.
- **Fix:** in your Vulkan code or a driver layer: create the image with offset 0, and bind it that much further into the
  memory.

## What to do

1. In `VkImageDrmFormatModifierExplicitCreateInfoEXT`, subtract the first plane's offset from every plane.
2. Create the image, and read its memory requirements. The memory must hold that size plus the offset.
3. Pass the offset as `memoryOffset` to `vkBindImageMemory`.

A layer that does this for a program above it also has to add the offset to the size it reports, and to the result of
`vkGetImageSubresourceLayout`.

**When it can't work:**

- `memoryOffset` must be a multiple of the image's alignment. If the plane's offset isn't, change how the buffer is laid
  out.
- Vulkan allows only offset 0 for memory that was allocated for one image (a dedicated allocation).

## How to check

Create an `R8G8_UNORM` image with an explicit modifier and an offset of 64. This driver refuses it, also through Android's
own Vulkan loader and without Zink.

The same error with an offset of 0 has another cause, such as a
[row spacing the driver doesn't take](../video-codecs/firefox-video-green-hardware-decoder-sessions.md).

## Tested on

- A small Android test program, and Chrome with VA-API video on Mesa Zink in xp, 1 October 2026. With the offset moved
  into the bind, a 20-second 1080p H.264 clip dropped 11 of 593 frames, and Chrome lost no more frames to failed imports.
- Arm's r54p1 and r38p1 weren't checked for this.
- Samsung's driver has a different fault with the same offset: it accepts it and
  [shows stripes](../xclipse/video-green-magenta-stripes.md).

## References

- Vulkan:
  [`VkImageDrmFormatModifierExplicitCreateInfoEXT`](https://registry.khronos.org/vulkan/specs/latest/man/html/VkImageDrmFormatModifierExplicitCreateInfoEXT.html)
  and [`VkBindImageMemoryInfo`](https://registry.khronos.org/vulkan/specs/latest/man/html/VkBindImageMemoryInfo.html)

**Also searched as:** dma-buf · chroma plane
