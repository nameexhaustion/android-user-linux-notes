[Field guide](../README.md) / [Projects](README.md)

# Firefox: known faults

Firefox for Linux. No fault in Firefox itself is recorded: these lie below it. xp carries no patch for it.

## In graphics drivers and Mesa

| Symptom | Devices | Fix |
|---|---|---|
| [Chrome and Firefox open black windows, Mali-G68](../graphics/mali/chrome-firefox-black-windows-dynamic-state.md) | SM-X610 | In a driver layer: hide one extension from Zink. **Workarounds for users:** start Chrome with `--use-angle=vulkan` or `--disable-gpu` |
| [Firefox's page goes black under a working toolbar](../graphics/mali/firefox-page-black-zink-render-pass-tracking.md) | PKM110, LDY-AN00 | In Zink: store depth, and delay image barriers. **Workarounds for users:** start the program with `ZINK_DEBUG=norp` |
| [Chrome turns black and Firefox video turns green](../graphics/adreno/chrome-black-firefox-green-video-no-dma-buf-import.md) | TB710FU | In a driver layer: import frames as `AHardwareBuffer`. **Workarounds for users:** use the Turnip driver instead |
| [Firefox tiles flash solid or show old content](../graphics/adreno/firefox-stale-tiles-zink-norp.md) | TB710FU | In Zink: ignore depth and stencil invalidation. **Workarounds for users:** remove `norp` from `ZINK_DEBUG` |
| [White rectangles cover the sidebar of Firefox's settings, on Turnip](../graphics/adreno/firefox-settings-sidebar-white-rectangles-turnip.md) | Adreno, model not recorded | None known. **Workarounds for users:** start Firefox with `TU_DEBUG=nolrz` |
| [Firefox scrolls at 35–40 fps](../graphics/mesa/zink-waits-for-gpu-before-each-frame.md) | SM-X610 | Partial: Mesa 26.2 fixes it on Qualcomm's driver, not on Arm's |
| [Firefox's hardware video stops with SIGILL in llvmpipe](../graphics/mesa/llvmpipe-sigill-without-sve.md) | TB710FU | Fixed in Mesa 26.2.5 |

## In the video driver

| Symptom | Devices | Fix |
|---|---|---|
| [Green and magenta stripes in Chrome and Firefox video](../graphics/xclipse/video-green-magenta-stripes.md) | SM-S731B | In the video driver: give each plane its own buffer. **Workarounds for users:** turn off hardware video decoding (not tested) |
| [Some videos on a page turn green in Firefox](../graphics/video-codecs/firefox-video-green-hardware-decoder-sessions.md) | YLE-W09 | In the video driver: three separate fixes. **Workarounds for users:** set `media.hardware-video-decoding.enabled` to `false` |
| [Black blocks over a remote desktop in Firefox](../graphics/video-codecs/firefox-black-blocks-qualcomm-av1-minimum-size.md) | YLE-W09, TB710FU | In the video driver or web app: decode regions below the decoder's minimum in software |

## In the container or host app

| Symptom | Devices | Fix |
|---|---|---|
| [Flatpak Firefox opens a black window](../graphics/adreno/firefox-flatpak-black-window-sandbox-recvmsg.md) | YLE-W09 | In the sandbox: allow `recvmsg` for the driver. **Workarounds for users:** use the Turnip driver instead |
| [Firefox's tabs crash in a loop, `EACCES` on a memfd](../android/app-sandbox/firefox-tabs-crash-memfd-reopen-eacces.md) | TB710FU, TB522FU | In the host app: answer with a duplicate descriptor |
| [Firefox closes when a tab is dragged to another window](../linux/x11-and-wayland/firefox-crashes-dragging-tab-invalid-finish.md) | Not recorded | In the compositor: send a drag only to the client's newest data device |
