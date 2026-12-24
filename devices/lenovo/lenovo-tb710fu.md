---
kind: device
model: TB710FU
---

# Lenovo Xiaoxin Pad Pro GT (TB710FU): known problems and fixes

▤ Lenovo TB710FU · Android 16 (ZUXOS 1.5) · Snapdragon 8 Gen 3 · Adreno 750, driver 512.762.37

Lenovo calls newer versions of ZUI "ZUXOS".

## Quirks of this device

Worst first.

| Problem | What helps |
|---|---|
| [The system interface restarts when an app shows a BGRA buffer](lenovo-tb710fu-bgra-buffer-restarts-system-ui.md) | In the app: show `R8G8B8A8` buffers only |
| [Swiping one window away in Recents ends the whole app](lenovo-zui-recents-swipe-ends-whole-app.md) | In the app: offer another way to close a window. **Workarounds for users:** close windows from the app itself |
| [Full-screen HDR video turns the screen grey, or half bright and half grey](lenovo-tb710fu-fullscreen-hdr-video-grey.md) | In the app: don't ask for 60 Hz during full-screen HDR. **Workarounds for users:** play the video in a window |
| [An ordinary page looks dimmed in an HDR-capable app, and flashes when menus open](lenovo-tb710fu-dims-hdr-capable-windows.md) | In the app: use extended range only while HDR plays |
| [The keyboard cover's touchpad does nothing in games with mouse look](lenovo-zui-touchpad-no-events-pointer-capture.md) | In the app: don't capture the pointer for this touchpad. **Workarounds for users:** use a mouse |
| [A stopped app doesn't answer when another app asks for its data](lenovo-zui-blocks-background-start-of-stopped-app.md) | In an app that is updated: do the work at the next start. Seen here with an app's own update receiver |
| [A see-through floating window shows flat grey](lenovo-zui-translucent-floating-window-shows-grey.md) | In the app: only the colour can be chosen |
| [Split screen can't show two windows of one app](lenovo-zui-split-screen-second-window-of-same-app.md) | In the app: offer your own list, and start the window with `FLAG_ACTIVITY_LAUNCH_ADJACENT` |
| [The wallpaper stays sharp behind a window that asks for blur](lenovo-zui-window-blur-not-drawn.md) | In the app: use a more opaque background |
| [Terminal text has stretched i and l and squeezed m](lenovo-zui-monospace-text-proportional.md) | In the app: load the monospace font from its file, or ship one |
| [ZUI undoes a refresh-rate limit set with adb](lenovo-zui-refresh-rate-setting-changes-by-itself.md) | None known. **Workarounds for users:** try another setting than **Intelligent** (not tested) |

## Also affects it

### Windows and input

| What you notice | What helps |
|---|---|
| [Dozens of apps are closed within seconds overnight](../../android/app-sandbox/apps-killed-overnight-during-backup.md) | None tested. In an app: turn cloud backup off if you can do without it |
| [A menu flashes open and closes when you click it with a mouse](../../android/windows-and-input/menu-closes-on-mouse-click-hover-exit.md) | In the app: ignore a hover exit with a button down, and tell a mouse by its tool type |
| [A two-finger touchpad swipe selects text](../../android/windows-and-input/two-finger-swipe-selects-text.md) | In the app: read the two-finger classification and scroll |
| [Gboard types no Chinese and no emoji in a terminal](../../android/windows-and-input/keyboard-no-chinese-or-emoji-in-password-type-field.md) | In the app: ask for plain text without suggestions |
| [A black band shows where the soft keyboard opens or closes](../../android/windows-and-input/black-band-when-soft-keyboard-opens-or-closes.md) | In the app: shrink after the keyboard has arrived, grow before it leaves |
| [Clicks from a virtual mouse or a touchpad tap do nothing in one app](../../android/windows-and-input/clicks-do-nothing-without-button-press-event.md) | In the app: take clicks without `ACTION_BUTTON_PRESS` (not tested on a device). **Workarounds for users:** use a real mouse |
| [An overlay stays under the soft keyboard while the app's window floats](../../android/windows-and-input/keyboard-covers-overlay-no-ime-inset-below-floating-window.md) | In the app: read the keyboard inset from a screen-sized context (position not checked) |
| [A drag between two windows of one app is ignored](../../android/windows-and-input/drag-between-own-windows-ignored-or-never-ends.md) | In the app: keep the drag's state for the whole app |

### Display and screen sharing

| What you notice | What helps |
|---|---|
| [The whole window gets brighter while an HDR video plays](../../android/display-and-capture/hdr-video-brightens-whole-window.md) | In the app: report a current HDR ratio of 1.0 |
| [Every window of an app drops to 48 fps](../../hardware/displays/frame-rate-request-slows-whole-app.md) | In the app: remove the frame rate request |
| [A 60 fps video gets stuck at 30 fps](../../hardware/displays/video-locks-panel-at-30-hz.md) | In the app: take the rate from the decoder |
| [A mirrored screen stays at 60 Hz](../../hardware/displays/mirrored-screen-stuck-at-60-hz.md) | In the mirroring tool, on Android 14 or later: ask for the panel's highest rate |
| [A remote view stays one key press behind](../../hardware/displays/mirrored-screen-one-change-behind.md) | In the mirroring tool, on Android 14 or later: ask for the panel's highest rate |
| [Screen mirroring falls 100–240 ms behind while scrolling](../../android/video/screen-mirroring-lags-frames-wait-in-encoder.md) | In the mirroring tool: hold the newest frame while the encoder has three |
| [A shared screen looks orange](../../android/display-and-capture/screen-share-tinted-by-night-light.md) | Turn Night Light off while you share |
| [Chrome's text is blurry on an external monitor](../../android/display-and-capture/blurry-window-surfacecontrol-destination-frame.md) | In the app: use a position and a crop, not a destination frame |
| [A screen share goes blank when the same app starts a second one](../../android/display-and-capture/second-screen-share-freezes-first-one.md) | In the app: end the first share yourself (not tested for this case). **Workarounds for users:** stop sharing, then share again |
| [The mouse pointer moves at 30 Hz over a still window](../../hardware/displays/mouse-pointer-moves-at-30-hz-over-still-window.md) | In the app: ask for a fast rate while the mouse moves |
| [10-bit video comes out of MediaCodec as 8-bit](../../android/video/ten-bit-video-becomes-eight-bit-p010.md) | In the app: ask for `COLOR_FormatYUVP010` |
| [Video is 1088 lines high instead of 1080](../../android/video/mediacodec-output-size-unknown-before-first-frame.md) | In the wrapper: read the size from the stream's headers |
| [Hardware video decoding still takes most of a CPU core](../../android/video/hardware-decoding-high-cpu-byte-buffers.md) | In the app: let the decoder write to a `Surface` |
| [Android asks twice for permission when Chrome for Linux shares once](../../android/display-and-capture/two-capture-dialogs-one-chrome-share.md) | In the portal: keep the first capture for 10 seconds and hand it over |

### Chrome, Firefox and Discord

| What you notice | What helps |
|---|---|
| [Chrome's window is scrambled](../../graphics/adreno/chrome-scrambled-ahardwarebuffer-opaque-fd.md) | Use Turnip |
| [Chrome turns black, or Firefox video green, when a video starts](../../graphics/adreno/chrome-black-firefox-green-video-no-dma-buf-import.md) | Use Turnip |
| [Black blocks and old frames in Chrome](../../android/display-and-capture/black-blocks-old-frames-missing-acquire-fence.md) | In the compositor: pass the buffer's fence on |
| [Black triangles in Chrome after the keyboard closes](../../graphics/mesa/chrome-black-wedges-zink-pipeline.md) | Update Mesa to 26.2.6 |
| [Chrome's share picker keeps flashing back](../../graphics/adreno/chrome-share-picker-keeps-flashing-back.md) | In the compatibility layer: keep the Android buffer alive as long as its dma-buf |
| [A Discord screen share freezes](../../android/video/screen-share-freezes-imagereader-limit.md) | In the app: acquire an image only when there is room for one |
| [A Discord stream shows frames out of order](../../linux/apps/discord-live-stream-frames-out-of-order.md) | In the VA-API driver: wait for the frame when it is drawn. **Workarounds for users:** turn off hardware decoding (not tested) |
| [Two live videos freeze in Chrome or Discord](../../linux/apps/two-videos-freeze-chromium-vaapi-lock.md) | In the VA-API driver: don't wait inside a call, wait when the frame is drawn |
| [AV1 video in Chrome jumps back and forth](../../linux/apps/chrome-video-jumps-back-and-forth-vaapi-av1.md) | Turn hardware decoding off, or use Firefox |
| [Black blocks in Firefox in a remote desktop](../../graphics/video-codecs/firefox-black-blocks-qualcomm-av1-minimum-size.md) | In the decoder's client: decode small streams in software |
| [Firefox tiles flash solid or show old content](../../graphics/adreno/firefox-stale-tiles-zink-norp.md) | Remove `norp` from `ZINK_DEBUG` |
| [Firefox's hardware video stops with `SIGILL`](../../graphics/mesa/llvmpipe-sigill-without-sve.md) | Update Mesa to 26.2.5 |
| [Discord's channel icons turn into squares](../../graphics/mesa/discord-icons-solid-squares.md) | Update Mesa to 26.2.5 |
| [WebGL is about ten times slower than in Android's Chrome](../../graphics/mesa/webgl-slow-zink-render-pass-per-draw.md) | Start Chrome with `--use-angle=vulkan` |
| [A window that redraws every frame costs far more GPU time](../../android/display-and-capture/window-buffers-uncompressed-more-gpu-work.md) | In the compositor: allocate compressed buffers and send their modifier |
| [Qualcomm's decoder holds frames back when a program needs each one at once](../../graphics/video-codecs/qualcomm-decoder-holds-frames-decode-order.md) | In the program: ask for decode order with two MediaCodec keys |
| [Qualcomm's H.264 encoder stalls after about 175 frames](../../graphics/video-codecs/qualcomm-h264-encoder-stalls-timestamps-too-close.md) | In the app: don't put timestamps closer together than frames arrive |
| [Firefox plays 30 fps video at about 20 fps](../../linux/x11-and-wayland/firefox-video-20-fps-frame-callback-clock.md) | In the compositor: send `CLOCK_MONOTONIC` times in frame callbacks |
| [Browser video stutters on a compositor with its own frame timer](../../linux/x11-and-wayland/video-uneven-frame-callbacks-not-on-vsync.md) | In the compositor: follow the screen's refresh, and offer `wp_presentation` |
| [Chrome keeps the screen in HDR mode, or uses twice the GPU time](../../linux/x11-and-wayland/chrome-hdr-mode-fp16-every-window.md) | In the compositor: prefer plain SDR until HDR content plays. **Workarounds for users:** `--disable-features=WaylandWpColorManagerV1` |
| [A VA-API driver works in FFmpeg but fails in Chrome](../../graphics/video-codecs/vaapi-driver-works-in-ffmpeg-fails-in-chrome.md) | In the VA-API driver: accept buffers in any order, and don't rely on `vaSyncSurface` |
| [Firefox's hardware-decoded video is green when a driver can't open `/dev/dma_heap` in the sandbox](../../graphics/video-codecs/firefox-video-green-hardware-decoder-sessions.md) | In the VA-API driver: use memory that the sandbox allows and the compositor can import |
| [Firefox for Linux doesn't use the hardware video encoder](../../linux/apps/firefox-no-hardware-video-encoding.md) | None known. **Workarounds for users:** use Chrome where the load of a call matters |
| [HDR video looks like SDR in Firefox for Linux](../../linux/apps/firefox-hdr-video-looks-sdr-pref.md) | None needed. **Workarounds for users:** set `gfx.color_management.hdr` to `true` (not tested under this name) |

### Blender and other graphics

| What you notice | What helps |
|---|---|
| [Blender has no floor grid](../../graphics/adreno/blender-grid-missing-adreno-750.md) | Run OpenGL on Turnip |
| [Blender starts without its solid objects](../../graphics/adreno/blender-solid-objects-missing-glthread.md) | Start it with `mesa_glthread=false` |
| [Blender EEVEE renders are too dark](../../graphics/adreno/blender-eevee-world-light-too-dark.md) | Use Turnip, or Qualcomm's driver from 512.842 |
| [ChatGPT's window repeats part of a message](../../graphics/mesa/zink-repeats-part-of-window.md) | Start it with `ZINK_DEBUG=norp` |
| [Minecraft sometimes crashes seconds after it starts](../../graphics/mesa/zink-random-crash-threaded-context.md) | Use Minecraft's own Vulkan renderer |
| [A program crashes in `vkAllocateMemory` when a screen share begins](../../graphics/adreno/vkallocatememory-crash-empty-export-struct.md) | In the program or layer: leave out an export struct without handle types |
| [Firefox is black or its icons are garbled](../../graphics/adreno/firefox-black-garbled-extended-dynamic-state.md) | Use Turnip |
| [Shaders with `OpCopyLogical` don't compile](../../graphics/adreno/opcopylogical-shader-compilation-failed.md) | Use Turnip, or compile for SPIR-V 1.3 or older |
| [Pipelines fail when shader values share a location](../../graphics/adreno/pipeline-vk-error-unknown-packed-varyings.md) | Use Turnip |
| [Pipelines fail when two outputs have one name](../../graphics/adreno/two-fragment-outputs-same-name-pipeline-fails.md) | Use Turnip |
| [Blender's Vulkan backend crashes](../../linux/apps/blender-vulkan-crash-swapchain-images.md) | Use Blender's OpenGL backend |
| [Vulkan programs run at a tenth of their speed in `MAILBOX` mode](../../android/display-and-capture/vulkan-mailbox-ten-times-slower-buffers-return-late.md) | In the window-system layer: at least 7 images |

### Linux programs

| What you notice | What helps |
|---|---|
| [Linux programs stop with "Permission denied" over something optional](../../android/app-sandbox/permission-denied-where-linux-programs-expect-unsupported.md) | In the app that hosts them: change the error it returns |
| [Linux programs die with "Bad system call"](../../android/app-sandbox/programs-die-with-sigsys-bad-system-call.md) | In the app that hosts them: catch SIGSYS and return `ENOSYS` |
| [Firefox's tabs crash in a loop inside an Android app](../../android/app-sandbox/firefox-tabs-crash-memfd-reopen-eacces.md) | In the app that hosts it: answer the reopen with a duplicate of the descriptor |
| [WebRTC calls never connect in Chrome for Linux](../../android/app-sandbox/chrome-webrtc-no-ice-candidates-netlink-refused.md) | In the app that hosts it: answer the refused network requests |
| [X11 apps are far too large](../../linux/x11-and-wayland/x11-apps-oversized.md) | Remove `GDK_SCALE`, restart the app on the monitor, or resize its window |
| [LibreOffice with GTK4 crashes the first time it starts](../../linux/apps/libreoffice-gtk4-crashes-on-first-start.md) | Start it again, or use GTK3 |
| [x86 Chrome fails and `/proc` is empty under FEX](../../linux/fex-and-wine/fex-empty-proc-breaks-chrome-in-x86-rootfs.md) | Remove the empty folders from the x86 root filesystem |
| [An app with its own PipeWire server crashes when a client connects](../../linux/system/pipewire-startup-thread.md) | In the app's PipeWire: copy the thread's name |
| [A permission or fingerprint prompt hides behind the app's own window](../../android/app-sandbox/permission-or-fingerprint-prompt-hidden-behind-app-window.md) | In the app: start it from the visible Activity, and bring it back. **Workarounds for users:** look for it in recent apps (not tested) |
| [Text has coloured fringes on a tablet or its monitor](../../linux/apps/coloured-fringes-around-text-rotating-screen.md) | In fontconfig: `rgba` none and slight hinting |
| [Discord's screen share button does nothing ("Unavailable cursor mode 2")](../../linux/apps/discord-share-button-does-nothing-cursor-mode.md) | In the desktop portal's backend: offer the embedded cursor mode |
| [Chrome and Electron drop up to half their frames](../../linux/x11-and-wayland/chrome-electron-drop-frames-buffer-released-late.md) | In the compositor: put the display's release fence into the dma-buf and release it at once |
| [Chrome's frames arrive one refresh late](../../linux/x11-and-wayland/chrome-frames-one-refresh-late-presentation-times.md) | In the compositor: move the reported presentation times to just before the deadline |
| [SDL2 programs don't start on Wayland](../../linux/x11-and-wayland/sdl2-video-driver-did-not-add-any-displays.md) | In the compositor: send `wl_output.done` after the xdg-output events |
| [LibreOffice drops double letters that a tool types](../../linux/x11-and-wayland/libreoffice-double-letters-typed-once-x11.md) | In the tool: pause 20 ms before the same key |
| [Landlock is missing](../../android/app-sandbox/landlock-enosys-on-android-kernels.md) | In the program: ask the kernel at run time |
| [Containers, Flatpak and AppImages fail: no namespaces, mounts or FUSE](../../android/app-sandbox/containers-flatpak-fail-no-namespaces-mount-fuse.md) | Unpack an AppImage, and copy with `sftp` instead of `sshfs` |
| [Chrome stops with "No usable sandbox!"](../../android/app-sandbox/chrome-electron-no-usable-sandbox.md) | `--no-sandbox`, only for pages you trust |
| [Flatpak apps find no GPU driver](../../graphics/mesa/flatpak-zink-failed-to-choose-pdev.md) | Choose software drawing |

### x86 programs under FEX

| What you notice | What helps |
|---|---|
| [x86 Discord or Parsec quits, loses screen sharing or has no sound](../../linux/fex-and-wine/fex-x86-apps-missing-egl-pipewire-alsa-packages.md) | In the x86 root filesystem: install `libegl1`, PipeWire's modules, `pipewire-bin` and `pipewire-alsa` |
| [x86 apps show boxes instead of emoji and Chinese, Japanese or Korean text](../../linux/fex-and-wine/fex-x86-apps-show-boxes-instead-of-emoji.md) | In the x86 root filesystem's fontconfig: read the ARM64 system's fonts through a new path |
| [x86 Chrome runs only with `--no-sandbox`](../../linux/fex-and-wine/fex-x86-chrome-sandbox-needs-seccomp.md) | In FEX: keep the program's memory limits apart from FEX's own memory, and set `NeedsSeccomp` to 1 |
| [x86 Chrome takes half a minute to start](../../linux/fex-and-wine/fex-x86-chrome-slow-start-multiblock.md) | In FEX's configuration: `"Multiblock": "0"`. Warm JavaScript is 20–30% slower |

## Seen, not explained

| What was seen | Version | What is known |
|---|---|---|
| During a screen share, a page that reads its own canvas back gets black ([picture below](#canvas-that-reads-back-black)) | Chrome 154 for Linux, Qualcomm's driver, 5 October 2026 | The captured frame had colour at its centre, the one place sampled. Which step fails is unknown, and no fix was tested |
| A black strip covered the top bar of YouTube | Chrome for Linux, 2 October 2026, once | It didn't come back in 15 more runs |
| The bottom inset that Android reports to a floating window is smaller than the navigation bar | Android 16 (ZUXOS 1.5), October 2026 | An app that keeps controls above the bar can use the bar's own height as the minimum |

### Canvas that reads back black

![Left, the page's canvas reads back black. Right, the one sample taken from the centre of the captured frame is a blue-grey.](assets/tb710fu-canvas-readback-black.svg)

*Illustration. Only the centre of the captured frame was sampled (Y 101, U 137, V 120). The blue-grey assumes ordinary
video-range BT.709, which wasn't recorded.*

## Not affected

- [Taps blocked by floating Gboard](lenovo-zui-gboard-blocks-bottom-edge.md): Gboard has no blocking strip here. This was read
  from the system, not tapped.
- [Lines and points missing with face culling](../../graphics/mali/lines-points-missing-face-culling.md): they are drawn correctly.
- [A refresh rate callback that misses changes](../oppo/oppo-coloros-refresh-rate-callback-misses-changes.md): the frame timelines were
  right here.
- [Idle windows that hold the screen at 30 Hz](../../hardware/displays/idle-windows-hold-panel-at-30-hz.md): this tablet seemed to follow the
  highest request instead.
