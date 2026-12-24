---
devices: [TB710FU]
component: Qualcomm Vulkan driver 512.762, images backed by an AHardwareBuffer
status: workaround-tested
---

# Chrome's window is scrambled on Adreno when a shared buffer is imported as OPAQUE_FD too

▤ Lenovo TB710FU · Android 16 · Snapdragon 8 Gen 3 · Adreno 750, Qualcomm driver 512.762

- **Symptom:** Chrome's window is black with small coloured blocks, or shows dotted columns. If the program
  reads the picture back on the GPU, it is right.
- **Cause:** the image was created for two kinds of shared memory at once, an `AHardwareBuffer` and
  `OPAQUE_FD`. Qualcomm's driver then arranges the pixels its own way, not the way the buffer and the display
  expect.
- **Fix:** in the Vulkan layer or driver wrapper: name only the `AHardwareBuffer` handle type.
  - **Workarounds for users:** use another driver, such as Turnip.

![The same browser window twice. With both handle types it is black with small coloured blocks. With AHardwareBuffer only, the page is normal.](assets/opaque-fd-scrambled.svg)

*Illustration. The blocks have the recorded shape, 16 × 4 pixels. Their colours and positions are invented.*

## What to do

This applies to code that offers Linux dma-bufs on Qualcomm's driver by turning them into
`AHardwareBuffer` imports.

Zink, Mesa's OpenGL driver on top of Vulkan, asks for `DMA_BUF | OPAQUE_FD` when it imports a dma-buf. If you
replace only `DMA_BUF` with the `AHardwareBuffer` type, `OPAQUE_FD` stays beside it. Remove it, so that
`VkExternalMemoryImageCreateInfo::handleTypes` holds
`VK_EXTERNAL_MEMORY_HANDLE_TYPE_ANDROID_HARDWARE_BUFFER_BIT_ANDROID` alone.

## How to check

Reading the picture back with the GPU isn't a test: even a second import looked right. Draw a known pattern
and map the buffer on the CPU, or look at the screen. Compare with a program whose images use one handle
type. `vkcube`, Firefox and `glmark2` were fine with the same driver.

## Details

| Buffer | What the driver did with both types | What it looked like |
|---|---|---|
| Compressed (UBWC) | Put the pixels at offset 0 and their metadata elsewhere | Black with 16 × 4 blocks |
| Linear | Used rows of 4,096 bytes, where Android's allocator had 5,120 | Dotted columns |

The driver doesn't accept these buffers as `OPAQUE_FD` in the first place. The second handle type came from
the wrapper's translation, so a program that talks to the driver directly may never meet this.

## Tested on

- Chrome for Linux, drawing through Zink, in xp, which supplied the dma-buf wrapper, on 3 October 2026.
- Only driver 512.762 was compared. Whether the driver reports the two types as compatible
  (`compatibleHandleTypes`) wasn't recorded.

## References

- Mesa: [merge request 40212](https://gitlab.freedesktop.org/mesa/mesa/-/merge_requests/40212), in 26.2, makes Zink leave out `OPAQUE_FD` when the driver
  says the two types aren't compatible. That may avoid this fault, depending on what the wrapper reports.
  Not tested.

**Also searched as:** `VK_EXTERNAL_MEMORY_HANDLE_TYPE_OPAQUE_FD_BIT` · garbled · row pitch
