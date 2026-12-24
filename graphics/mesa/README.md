[Field guide](../../README.md) / [Graphics](../README.md)

# Mesa: faults in Mesa itself

These can appear with more than one GPU driver. Most are in Zink, which runs OpenGL programs on a Vulkan driver.

| Symptom | Devices | Fix |
|---|---|---|
| [Some textures look blocky instead of smooth](linear-filtering-returns-one-texel.md) | SM-S731B | In Zink: blend in the shader. In a program: choose another format |
| [Programs crash in `eglCreateContext` on ARM64](arm64-llvmpipe-stack.md) | TB522FU, YLE-W09, CPH2343 | Fixed in LLVM 22.1.5 |
| [Discord's channel icons turn into solid squares](discord-icons-solid-squares.md) | TB710FU | Fixed in Mesa 26.2.0, with a follow-up in 26.2.5. **Workarounds for users:** on an older Mesa, start the program with `ZINK_DEBUG=norp` |
| [ChatGPT's window repeats part of a message](zink-repeats-part-of-window.md) | TB710FU | In Zink: don't discard when a pass can still split. **Workarounds for users:** start the program with `ZINK_DEBUG=norp` |
| [Black triangles cover part of Chrome after the keyboard closes](chrome-black-wedges-zink-pipeline.md) | TB710FU | Fixed in Mesa 26.2.6. **Workarounds for users:** on an older Mesa, use the Turnip driver instead |
| [Firefox's hardware video stops with SIGILL in llvmpipe](llvmpipe-sigill-without-sve.md) | TB710FU | Fixed in Mesa 26.2.5 |
| [Zink doesn't start after updating to Mesa 26.2](zink-26-2-needs-maintenance5.md) | SM-S731B, TB336FU, CPH2343, PKM110 | In the driver: offer `maintenance5`, which Mesa requires on purpose. **Workarounds for users:** use an older Mesa, or the Turnip driver on an Adreno GPU it supports |
| [Chrome loses the GPU after a Mesa update when a patched Mesa replaced only some files](patched-mesa-loses-gpu-after-distribution-update.md) | SM-S731B, CPH2343 | In the package: ship a complete set under its own names, and select it through glvnd |
| [`GL_LUMINANCE4_ALPHA4` textures swap brightness and transparency](luminance4-alpha4-swapped.md) | TB336FU, PKM110, SM-S731B | In Zink: treat the format as unsupported |
| [Minecraft sometimes crashes seconds after starting](zink-random-crash-threaded-context.md) | TB710FU | In Mesa: allocate the render pass list at full size. **Workarounds for users:** switch Minecraft to its own Vulkan renderer |
| [Chromium apps scroll slowly on X11](chromium-slow-scrolling-x11-kopper-copies.md) | YLE-W09 | In Mesa: count only reads that need a copy. **Workarounds for users:** start the app on Wayland |
| [Firefox scrolls at 35–40 fps](zink-waits-for-gpu-before-each-frame.md) | SM-X610 | Partial: Mesa 26.2 fixes it on Qualcomm's driver, not on Arm's |
| [WebGL runs about ten times slower](webgl-slow-zink-render-pass-per-draw.md) | TB710FU | In Mesa: delay the barrier until a shader reads the texture. **Workarounds for users:** start Chrome with `--use-angle=vulkan` |
| [WebRTC video from a canvas is stuck at 640×360 in Chrome: "driver can't handle INVALID<->LINEAR!"](chrome-webrtc-stuck-at-360p-invalid-linear-modifier.md) | PKM110 | Fixed in Mesa 26.1.0 for Arm's driver, and in 26.2.0 for Qualcomm's |
| [Flatpak apps print "ZINK: failed to choose pdev" and draw without the GPU](flatpak-zink-failed-to-choose-pdev.md) | CPH2343, TB710FU, PKM110 | In the Linux environment: supply the driver as a Flatpak GL extension. **Workarounds for users:** choose software drawing, which stops the messages |
| [Unigine Heaven is white in Wine: "#extension directive is not allowed in the middle of a shader"](unigine-heaven-white-scene-extension-directive.md) | PKM110 | In Mesa: match `Heaven.exe` too (not tried). **Workarounds for users:** set one variable |
| [OpenGL silently runs on the CPU (llvmpipe) on an Adreno 619 with Qualcomm's driver](zink-software-rendering-no-timeline-semaphore-adreno-619.md) | CPH2343 | In the app or container: choose Qualcomm's driver only if it has timeline semaphores. **Workarounds for users:** use the Turnip driver instead |
| [`clinfo` finds no OpenCL device with Mesa's rusticl](rusticl-opencl-no-device-zink.md) | PKM110, CPH2343 | In the container or host app: set `RUSTICL_ENABLE=zink`. **Workarounds for users:** start the program with it |
| [Turnip can't create a swapchain in a container: `ErrorOutOfDeviceMemory`](turnip-swapchain-out-of-device-memory-dma-heap.md) | CPH2343 | In the container or host app: pass on `/dev/dma_heap` and `/dev/ion`, whichever exists |
