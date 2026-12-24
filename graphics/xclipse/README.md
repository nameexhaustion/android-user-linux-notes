[Field guide](../../README.md) / [Graphics](../README.md)

# Xclipse: faults on Samsung's GPUs

All of these were seen on the Xclipse 940.

| Symptom | Devices | Fix |
|---|---|---|
| [Video and thumbnails are white in Chrome with Mesa 26.2](chrome-white-video-mesa-26-2.md) | SM-S731B | In the video driver: write to two buffers. **Workarounds for users:** in xp, use Mesa 26.0.8 |
| [Green and magenta stripes in Chrome and Firefox video](video-green-magenta-stripes.md) | SM-S731B | In the video driver: give each plane its own buffer. **Workarounds for users:** turn off hardware video decoding (not tested) |
| ["DXVK: No adapters found": Windows games don't start](dxvk-no-adapters-found-bc-textures.md) | SM-S731B, PKM110 | None known in DXVK. **Workarounds for users:** on the Mali phone, use WineD3D |
| [`VK_ERROR_INCOMPATIBLE_DRIVER` in a Flatpak or bubblewrap sandbox](vulkan-incompatible-driver-inside-sandbox.md) | SM-S731B | In the sandbox or host app: give the program the GPU's render node and three `/sys` entries. **Workarounds for users:** choose software drawing |

The [swapped `GL_LUMINANCE4_ALPHA4` format](../mesa/luminance4-alpha4-swapped.md) and [Zink's new requirement in Mesa
26.2](../mesa/zink-26-2-needs-maintenance5.md) affect Xclipse too.
