[Field guide](../../README.md) / [Graphics](../README.md)

# Mali: faults on Arm's GPUs

Most of these were seen in OpenGL programs that reach Arm's driver through Mesa's Zink, which runs OpenGL on Vulkan.

| Symptom | Devices | Fix |
|---|---|---|
| [Chrome and Firefox open black windows, Mali-G68](chrome-firefox-black-windows-dynamic-state.md) | SM-X610 | In a driver layer: hide one extension from Zink. **Workarounds for users:** start Chrome with `--use-angle=vulkan` or `--disable-gpu` |
| [Firefox's page goes black under a working toolbar](firefox-page-black-zink-render-pass-tracking.md) | PKM110, LDY-AN00 | In Zink: store depth, and delay image barriers. **Workarounds for users:** start the program with `ZINK_DEBUG=norp` |
| [HDR video makes the whole browser flash, Mali-G615](hdr-video-browser-flicker.md) | PKM110 | In a driver layer: keep old image views alive. **Workarounds for users:** switch to fullscreen and back, which stopped it once |
| [Ten-bit video differs slightly from software decoding](ten-bit-video-codes-too-high.md) | PKM110 | In the shader: scale by 1020 on this driver |
| [Old OpenGL programs draw textures in one colour](textures-one-colour-zink-fixed-function.md) | TB336FU, PKM110, LDY-AN00 | In a driver layer: read the shader input as one vector. **Workarounds for users:** use software rendering |
| [OpenGL runs on the CPU (llvmpipe): Zink needs `nullDescriptor`](zink-software-rendering-no-null-descriptor.md) | PKM110, TB336FU | In a driver layer: stand in for the feature, which Mesa requires on purpose |
| [`textureLod` picks too small a mip level, r54p1](wrong-mip-level-negative-lod-with-bias.md) | LDY-AN00 | In the shader: add the bias yourself (not tried) |
| [Lines and points disappear with face culling](lines-points-missing-face-culling.md) | PKM110 | Fixed by Arm in r49p3 and r52p0 |
| [Tessellated shapes are missing](tessellation-draws-nothing-zink.md) | PKM110, LDY-AN00 | None known. Patch outputs work in your own shaders. **Workarounds for users:** turn tessellation off (not tried) |
| [The GPU process crashes at once on r54p1](gpu-process-crash-r54p1-instance-dispatch.md) | LDY-AN00 | In the code that loads the driver: replace the loader's marker |
| [Chrome's GPU process exits with "Requested version is not supported"](chrome-gpu-process-exits-no-vertex-divisor.md) | PKM110 | In a driver layer: offer the extension with a divisor of 1 |
| [`vkGetMemoryFdKHR` reports success but returns no file descriptor](vkgetmemoryfdkhr-success-without-fd.md) | PKM110 | In the calling code: set the variable to -1 first, and check it afterwards |
| [Every video frame fails to import: `VK_ERROR_INVALID_DRM_FORMAT_MODIFIER_PLANE_LAYOUT_EXT`](video-frames-fail-nonzero-plane-offset.md) | PKM110 | In a driver layer or your Vulkan code: create the image at offset 0, and bind it further into the memory |
| [An `AHardwareBuffer` reads as garbage on a MediaTek phone](ahardwarebuffer-afbc-read-as-linear.md) | PKM110 | In the app: add `CPU_READ_RARELY`, or pass the AFBC modifier on |
| [Importing an `AHardwareBuffer`'s first file descriptor fails on a MediaTek phone](ahardwarebuffer-first-descriptor-is-not-the-picture.md) | PKM110 | In the app: choose the first descriptor large enough for the picture |

H.264 video that is black on a MediaTek device can be a
[decoder format fault](../video-codecs/chrome-black-video-mediatek-h264-overlay.md), as can [blur that stays in a shared
screen](../video-codecs/mediatek-hevc-blur.md). Windows games that stop with "DXVK: No
adapters found" are [on the Xclipse list](../xclipse/dxvk-no-adapters-found-bc-textures.md), and [swapped brightness and
transparency](../mesa/luminance4-alpha4-swapped.md) is on the Mesa list. Both affect Mali too.
