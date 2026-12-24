---
devices: [PKM110, TB710FU]
component: Apps that allocate AHardwareBuffers for another program to draw into
status: workaround-tested
---

# A window that redraws every frame costs far more GPU time because its buffers aren't compressed

▤ Lenovo TB710FU · Android 16 · Snapdragon 8 Gen 3 · Adreno 750, Turnip driver<br>
📱 OPPO PKM110 · Android 16 · Dimensity 8350 · Mali-G615 MC6, Arm driver r44p1

- **Symptom:** a Linux program shown by an Android app keeps the GPU busier, and draws fewer frames, than the same drawing should need.
- **Cause:** the app's buffers hold plain rows of pixels. GPUs save memory traffic by compressing pictures, but Qualcomm's allocator
  doesn't compress these buffers unless asked, and MediaTek's stops when the app asks for CPU access.
- **Fix:** in the compositor: allocate compressed RGBA buffers and send their DRM format modifier to the program.

## What it saves

| Device | Test | Plain rows | Compressed |
|---|---|---|---|
| TB710FU | Chrome redrawing a maximized window | 56% GPU at 72–74 fps | 40% GPU at 91 fps |
| PKM110 | `vkmark`, phong scene | 749 fps | 940 fps |
| PKM110 | `vkmark`, cube scene | 1,371 fps | 1,341 fps |

On the TB710FU that is about 43% less GPU time for each frame. Scenes that are light on the GPU gain little or nothing.

## What to do

| | Qualcomm (UBWC) | MediaTek with Mali (AFBC) |
|---|---|---|
| **Allocate RGBA with** | GPU drawing, GPU reading, display, and `AHARDWAREBUFFER_USAGE_VENDOR_0` | GPU drawing, GPU reading and display, no CPU access |
| **Check the result** | The handle's integers start with `0x676d736d`, and the next has bit `0x08000000` | Integer 14 of the handle is `0x0c310001` |
| **Send the modifier** | `0x0500000000000001` (`DRM_FORMAT_MOD_QCOM_COMPRESSED`) | `0x0800000000000072` |

- **Always check, and fall back to plain rows.** These flags and handle fields belong to the maker and can change.
- **Only offer it to programs that accept the modifier.** Others need plain rows.
- **Send a stride that isn't zero.** Mesa's EGL refuses a zero. Use the one for plain rows.
- **Use RGBA.** BGRA and 16-bit buffers stayed uncompressed in xp. Arm's driver has no AFBC for BGRA.

## How to check

Draw a known pattern into both kinds of buffer and compare them on the screen. On the TB710FU there was no difference.

## Tested on

- xp on the PKM110 on 1 October 2026 and the TB710FU on 2 October 2026. On the CPH2343 (Adreno 619) buffers are also uncompressed by
  default; the saving wasn't measured there.
- Battery use wasn't measured.

## See also

- [An AHardwareBuffer reads as garbage because it is compressed](../../graphics/mali/ahardwarebuffer-afbc-read-as-linear.md)
- [Old compression flags restart a phone with an Adreno 619](../../graphics/adreno/chrome-hdr-video-restarts-phone-adreno-619.md)

**Also searched as:** `GRALLOC_USAGE_PRIVATE_ALLOC_UBWC` · framebuffer compression · linear buffer · gralloc
