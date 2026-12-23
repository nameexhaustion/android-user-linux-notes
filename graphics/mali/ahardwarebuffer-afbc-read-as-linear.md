---
devices: [PKM110]
component: MediaTek's graphics allocator (gralloc) with Arm's r44p1 driver, AFBC compression
status: workaround-tested
---

# An AHardwareBuffer reads as garbage on a MediaTek phone because it is compressed (AFBC)

📱 OPPO PKM110 · Android 16 · Dimensity 8350 · Mali-G615 MC6, Arm driver r44p1

- **Symptom:** a program shares an `AHardwareBuffer` as a dma-buf, or reads it on the CPU, and gets the wrong pixels.
  `AHardwareBuffer_lock` reports no error. The same code is right on an Adreno 619 phone.
- **Cause:** the phone stores buffers that only the GPU and display use in Arm's compressed layout, AFBC. The code treats the
  bytes as plain rows of pixels.
- **Fix:** in the app: add `CPU_READ_RARELY` when you allocate, which gives plain rows, or pass the layout on as a DRM format modifier.
  Don't add it to [buffers with the video decoder flag](#video-decoder-buffers).

## What to do

**Simple:** ask for any CPU access. This turns compression off, which [costs GPU time](../../android/display-and-capture/window-buffers-uncompressed-more-gpu-work.md).

**Faster:** keep the compression and tell the importer about it. For an RGBA buffer used by the GPU and the display, the modifier
was `0x0800000000000072` (AFBC, 32 × 8 blocks, YTR, split, sparse). Arm's driver imported the dma-buf with it through
`VK_EXT_image_drm_format_modifier`, and every pixel matched.

Don't fix the modifier in your code for all phones: it depends on the usage flags, as below. Read it from the allocator's
metadata, or check that the buffer is the kind you expect and fall back to plain rows.

**Read the right metadata field.** Through the allocator's mapper (`IMapper` version 5):

| Field | For a compressed buffer |
|---|---|
| `PixelFormatModifier` | The AFBC modifier. Use this one |
| `arm.graphics.Compression` | 0, as for a plain buffer. Don't use it |
| `PlaneLayouts` | Describes plain rows of 7,680 bytes at 1920 pixels wide. Arm's Vulkan driver reports 960 bytes, a row of AFBC headers |

The mapper isn't part of the public NDK. It was read from a separate test program, not from inside an app.

## Which buffers are compressed

| RGBA buffer used for | Layout |
|---|---|
| GPU drawing, GPU reading and the display | AFBC, `0x0800000000000072` |
| GPU drawing and reading only | AFBC, `0x0800000000000351` |
| Any of these with CPU access, even `RARELY` | Plain rows |
| With `FRONT_BUFFER` or `VIDEO_ENCODE` | Plain rows |

- **Camera images** follow the same rule: compressed when only the GPU reads them, plain NV21 with `CPU_READ`.
- **BGRA buffers** (format 5) come out as compressed *RGBA*, although the allocation succeeds. Arm's driver has no AFBC for BGRA.
  With CPU access the buffer is real BGRA in plain rows. Whether the display accepts that wasn't tried here; on another device
  [showing one restarted the system interface](../../devices/lenovo/lenovo-tb710fu-bgra-buffer-restarts-system-ui.md).

## Video decoder buffers

Here `CPU_READ_RARELY` does harm. The test allocated `AHARDWAREBUFFER_FORMAT_Y8Cb8Cr8_420` buffers for the GPU with the video
decoder's usage flag (bit 22, which the NDK doesn't name) and imported them into Arm's Vulkan driver:

| Usage | Layout | Import as an `AHardwareBuffer` |
|---|---|---|
| Decoder flag | AFBC, `0x0800000000000041` | Works, as an external format |
| Decoder flag and `CPU_READ_RARELY` | Three separate planes, I420 (`YU12`) | Fails with `VK_ERROR_INVALID_EXTERNAL_HANDLE` |

So leave out CPU access for such buffers if the GPU has to read them. Buffers from a running decoder weren't part of this test.

## How to check

Compare the size of the dma-buf with stride × height × 4. At 1080 × 2400 the plain buffer had 10,444,800 bytes and the compressed one
10,608,640: a header of 16 bytes for each block comes first.

Don't check a compressed buffer with `AHardwareBuffer_lock`. It succeeds and returns the compressed bytes. Import the buffer with
Arm's own `AHardwareBuffer` support and compare on the GPU.

## Tested on

- A test program on 30 September 2026 that wrote and read each buffer by copy and by drawing, at 1920 × 1080 and 1080 × 2400, and
  compared every pixel. The modifier path then ran in xp with `vkcube`, `vkmark` and Chrome.
- The camera rule was checked on 22 November 2026. The TB336FU (Mali-G57) and CPH2343 (Adreno 619) gave plain rows in every
  combination tried.
- Other MediaTek chips and driver versions may use other layouts. They weren't checked for window buffers.

## References

- Linux kernel: [Arm Framebuffer Compression modifiers](https://docs.kernel.org/gpu/afbc.html)
