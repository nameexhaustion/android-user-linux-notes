[Field guide](../README.md) / [Projects](README.md)

# Chromium and Electron: known faults

Chrome for Linux, and the Electron apps that build on it. Most of these faults lie below the browser. xp carries no patch for it.

## In Chromium or Electron

| Symptom | Devices | Fix |
|---|---|---|
| [Chrome Dev scrolls too little on a touchpad](../linux/apps/chrome-dev-scrolls-less-on-touchpad.md) | TB522FU | None known. **Workarounds for users:** start Chrome with `--disable-features=WaylandUnscaledTouchpadScrolling` |
| [Obsidian from Flathub stays light when the system is dark](../linux/apps/obsidian-flatpak-stays-light-adwaita-dark-missing.md) | TB522FU | In Chromium: changed in a later version (not tested). **Workarounds for users:** give Flatpak apps the `Adwaita-dark` theme |
| [Programs started by an Electron app hold on to graphics memory](../linux/apps/electron-child-processes-keep-window-buffers.md) | YLE-W09 | In Electron: mark the buffers close-on-exec (not tried). **Workarounds for users:** quit those programs |
| [Chrome 156 follows each switch between light and dark one step late](../linux/apps/chrome-156-light-dark-switch-one-step-late.md) | YLE-W09 | Not seen in Chrome 158. **Workarounds for users:** update, or restart Chrome after a switch |
| [An X11 Chromium or Electron window is frozen and takes no input after it is shown again](../linux/x11-and-wayland/x11-electron-window-frozen-net-wm-state-hidden.md) | TB522FU | In the compositor: clear `_NET_WM_STATE_HIDDEN` for X11 windows too. **Workarounds for users:** focus another window, then go back |
| [An Electron app under Xwayland keeps using the CPU while its window is hidden](../linux/x11-and-wayland/electron-x11-app-keeps-drawing-while-hidden.md) | YLE-W09, CPH2343 | In the compositor: report about 15 Hz to Xwayland while no window shows. **Workarounds for users:** start the app on Wayland |
| ["Update available" in Claude Desktop seems to do nothing, or opens ChatGPT](../linux/apps/claude-desktop-update-available-opens-another-app.md) | YLE-W09 | In the compositor: bring the X11 program forward. **Workarounds for users:** update with apt, and install a web browser (neither tried) |

## Cause not known

| Symptom | Devices | Fix |
|---|---|---|
| [Chrome uses about 630 MB more graphics memory for a 4K video](../linux/apps/chrome-4k-video-graphics-memory.md) | PKM110 | None known. **Workarounds for users:** start Chrome with `--disable-accelerated-video-decode`, at the cost of CPU time |
| [Chrome opens the front camera instead of the rear one](../linux/apps/chrome-opens-wrong-camera.md) | TB336FU | In the web page: request the exact camera ID. **Workarounds for users:** put the camera first in `chrome://settings/content/camera` |
| [Text reads backwards in Chrome's camera preview](../linux/apps/chrome-rear-camera-preview-mirrored.md) | Not device-specific | None known. Others see it the right way round |

## In graphics drivers

| Symptom | Devices | Fix |
|---|---|---|
| [The whole phone restarts during a 10-bit or HDR video in Chrome for Linux](../graphics/adreno/chrome-hdr-video-restarts-phone-adreno-619.md) | CPH2343 | In Turnip: clear old compression flags. **Workarounds for users:** play 8-bit video, or turn off Chrome's GPU use |
| [Chrome turns black and Firefox video turns green](../graphics/adreno/chrome-black-firefox-green-video-no-dma-buf-import.md) | TB710FU | In a driver layer: import frames as `AHardwareBuffer`. **Workarounds for users:** use the Turnip driver instead |
| [Chrome's window is scrambled](../graphics/adreno/chrome-scrambled-ahardwarebuffer-opaque-fd.md) | TB710FU | In the driver layer: name only the `AHardwareBuffer` handle type. **Workarounds for users:** use another driver, such as Turnip |
| [Chrome and Firefox open black windows, Mali-G68](../graphics/mali/chrome-firefox-black-windows-dynamic-state.md) | SM-X610 | In a driver layer: hide one extension from Zink. **Workarounds for users:** start Chrome with `--use-angle=vulkan` or `--disable-gpu` |
| [HDR video makes the whole browser flash, Mali-G615](../graphics/mali/hdr-video-browser-flicker.md) | PKM110 | In a driver layer: keep old image views alive. **Workarounds for users:** switch to fullscreen and back, which stopped it once |
| [Lines and points disappear with face culling](../graphics/mali/lines-points-missing-face-culling.md) | PKM110 | Fixed by Arm in r49p3 and r52p0 |
| [The GPU process crashes at once on r54p1](../graphics/mali/gpu-process-crash-r54p1-instance-dispatch.md) | LDY-AN00 | In the code that loads the driver: replace the loader's marker |
| [The GPU process exits with "Requested version is not supported", Mali-G615](../graphics/mali/chrome-gpu-process-exits-no-vertex-divisor.md) | PKM110 | In a driver layer: offer the extension with a divisor of 1 |
| [Every video frame fails to import, Mali-G615](../graphics/mali/video-frames-fail-nonzero-plane-offset.md) | PKM110 | In a driver layer or your Vulkan code: create the image at offset 0, and bind it further into the memory |

## In Mesa

| Symptom | Devices | Fix |
|---|---|---|
| [Black triangles cover part of Chrome after the keyboard closes](../graphics/mesa/chrome-black-wedges-zink-pipeline.md) | TB710FU | Fixed in Mesa 26.2.6. **Workarounds for users:** on an older Mesa, use the Turnip driver instead |
| [Chromium apps scroll slowly on X11](../graphics/mesa/chromium-slow-scrolling-x11-kopper-copies.md) | YLE-W09 | In Mesa: count only reads that need a copy. **Workarounds for users:** start the app on Wayland |
| [WebGL runs about ten times slower](../graphics/mesa/webgl-slow-zink-render-pass-per-draw.md) | TB710FU | In Mesa: delay the barrier until a shader reads the texture. **Workarounds for users:** start Chrome with `--use-angle=vulkan` |
| [WebRTC video from a canvas is stuck at 640×360](../graphics/mesa/chrome-webrtc-stuck-at-360p-invalid-linear-modifier.md) | PKM110 | Fixed in Mesa 26.1.0 for Arm's driver, and in 26.2.0 for Qualcomm's |
| [Video and thumbnails are white in Chrome with Mesa 26.2](../graphics/xclipse/chrome-white-video-mesa-26-2.md) | SM-S731B | In the video driver: write to two buffers. **Workarounds for users:** in xp, use Mesa 26.0.8 |
| [Discord's channel icons turn into solid squares](../graphics/mesa/discord-icons-solid-squares.md) | TB710FU | Fixed in Mesa 26.2.0, with a follow-up in 26.2.5. **Workarounds for users:** on an older Mesa, start the program with `ZINK_DEBUG=norp` |
| [ChatGPT's window repeats part of a message](../graphics/mesa/zink-repeats-part-of-window.md) | TB710FU | In Zink: don't discard when a pass can still split. **Workarounds for users:** start the program with `ZINK_DEBUG=norp` |

## In the video driver

| Symptom | Devices | Fix |
|---|---|---|
| [Green and magenta stripes in Chrome and Firefox video](../graphics/xclipse/video-green-magenta-stripes.md) | SM-S731B | In the video driver: give each plane its own buffer. **Workarounds for users:** turn off hardware video decoding (not tested) |
| [H.264 video is black in Chrome on a MediaTek device](../graphics/video-codecs/chrome-black-video-mediatek-h264-overlay.md) | TB336FU | In the video driver: leave out overlay output |
| [Chrome flashes between old and new scenes after seeking](../graphics/video-codecs/chrome-old-frames-after-seeking-mediatek.md) | LDY-AN00 | In the video driver: hold back work while pictures are still being decoded |
| [Chrome for Linux doesn't use the hardware H.264 encoder on a MediaTek phone](../graphics/video-codecs/chrome-software-encoding-mediatek-h264-vbr-only.md) | PKM110 | In the VA-API driver: offer CBR |
| [A Discord stream shows frames out of order](../linux/apps/discord-live-stream-frames-out-of-order.md) | TB710FU, TB336FU | In the VA-API driver: wait for the frame when it is drawn. **Workarounds for users:** turn off hardware decoding (not tested) |
| [Two streams freeze in Discord or play at a low frame rate in Chrome](../linux/apps/two-videos-freeze-chromium-vaapi-lock.md) | TB710FU, CPH2343 | Use the VA-API driver's own name and wait when drawing each frame, outside the lock |
| [AV1 video in Chrome jumps back and forth](../linux/apps/chrome-video-jumps-back-and-forth-vaapi-av1.md) | TB710FU | In the VA-API driver: output hidden frames at once. **Workarounds for users:** turn off hardware decoding, or use Firefox |

## In the compositor, container or host app

| Symptom | Devices | Fix |
|---|---|---|
| [Chrome never loads a page with a new profile](../linux/apps/chrome-stuck-loading-hidden-keyring-dialog.md) | PKM110 | In the window manager: keep the keyring's prompt on top. **Workarounds for users:** find the hidden dialog and answer or cancel it |
| [Emoji typed through a virtual keyboard show as boxes in Chrome](../linux/x11-and-wayland/emoji-typed-as-keys-show-boxes-in-chrome.md) | Not recorded | In the compositor: send them with text-input-v3 (not checked in Chrome) |
| [Chrome's share picker keeps flashing back after it closes](../graphics/adreno/chrome-share-picker-keeps-flashing-back.md) | TB710FU | In the driver layer: keep the buffer alive while any process holds it |
| [Black blocks and old frames in Chrome for Linux](../android/display-and-capture/black-blocks-old-frames-missing-acquire-fence.md) | TB710FU, SM-X610 | In the compositor: pass on the buffer's fence |
| [Chrome's text is blurry on a monitor while Firefox is sharp](../android/display-and-capture/blurry-window-surfacecontrol-destination-frame.md) | TB710FU | In the app: place the layer with a position and a crop |
| [Chrome's GPU process exits, or Firefox loses WebGL, once `libpci3` is installed](../android/app-sandbox/chrome-gpu-process-exits-libpci-installed.md) | PKM110, CPH2343 | In the host app: show an empty PCI directory. **Workarounds for users:** remove `libpci3` if nothing needs it |
| [WebRTC calls find no ICE candidates, and no network interfaces are listed](../android/app-sandbox/chrome-webrtc-no-ice-candidates-netlink-refused.md) | TB710FU | In the host app: answer the refused requests |
| [Chrome's share picker offers only tabs](../linux/apps/chrome-share-picker-shows-only-tabs.md) | Not device-specific | In the package or container: include the PipeWire client library and its configuration. **Workarounds for users:** install both, then restart Chrome |
| [Chrome and Electron drop up to half their frames](../linux/x11-and-wayland/chrome-electron-drop-frames-buffer-released-late.md) | TB522FU, TB710FU | In the compositor: put the display's release fence into the dma-buf and release it at once |
| [Chrome's frames arrive one refresh late](../linux/x11-and-wayland/chrome-frames-one-refresh-late-presentation-times.md) | TB710FU | In the compositor: move the reported presentation times to just before the deadline |
| [A page's fullscreen button does nothing in Chrome](../linux/x11-and-wayland/chrome-wayland-page-fullscreen-does-nothing.md) | PKM110 | In the compositor: list `fullscreen` in `wm_capabilities` |
| [VS Code or Discord is blurry with black strips on one monitor](../linux/x11-and-wayland/electron-blurry-black-strips-scale-below-one.md) | Not recorded | In the compositor: never send a scale below 1. **Workarounds for users:** choose a larger display size |
| [Discord's screen share button does nothing ("Unavailable cursor mode 2")](../linux/apps/discord-share-button-does-nothing-cursor-mode.md) | TB710FU | In the desktop portal's backend: offer the embedded cursor mode |
| [A virtual webcam looks too dark in Chrome: dark areas turn black](../linux/apps/chrome-webcam-dark-areas-black-full-range.md) | Not recorded | In the program that feeds the webcam: convert to limited range |
