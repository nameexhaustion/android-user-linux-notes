[Field guide](../../README.md) / [Android](../README.md)

# Display and capture: sharing, mirroring and how windows are drawn

Faults in what Android shows, and in what it hands to screen sharing and mirroring apps.

## Sharing and mirroring

| Symptom | Devices | Fix |
|---|---|---|
| [A screen share looks orange](screen-share-tinted-by-night-light.md) | TB710FU | In the capture app: measure the tint and apply its inverse. **Workarounds for users:** turn Night Light off while you share |
| [A screen share turns black: "App content hidden from screen share for security"](screen-share-black-one-time-code-notification.md) | YLE-W09 | In the app: keep words that look like codes out of lasting notifications. **Workarounds for users:** dismiss the notification and share again |
| [A screen share goes blank when the same app starts a second one](second-screen-share-freezes-first-one.md) | TB710FU | In the app: end the first share yourself (not tested for this case). **Workarounds for users:** stop sharing, then share again |
| [An app that shares the screen stops responding when the phone is rotated](app-freezes-when-rotating-during-screen-share.md) | CPH2343 | None known for the freeze. In the app: run the share on its own thread, so that it keeps going. **Workarounds for users:** don't rotate the phone while you share (not tested) |
| [Sharing the entire screen shows the tablet instead of the extended monitor](entire-screen-share-misses-extended-monitor.md) | YLE-W09 | In the app: let the user choose the screen. **Workarounds for users:** pick the monitor in Android's share dialog, or use Mirror mode |
| [A mirrored monitor shows one flat dark brown](mirrored-monitor-flat-brown-app-overlay.md) | SM-S731B, TB522FU | In the app: never add an overlay to a mirroring display. **Workarounds for users:** turn off the app that tints the screen, or stop mirroring |
| [A mirroring tool misses display changes on Android 17](display-listener-misses-changes-android-17.md) | YLE-W09, TB522FU | In the tool: look up the listener's event constants by name |
| [A tint or overlay stays on the screen after its adb tool was killed](overlay-layer-stays-after-shell-tool-was-killed.md) | YLE-W09 | In the tool: attach only a mirror of a container without a parent. **Workarounds for users:** restart the device |
| [Turn a tablet's own screen off while it keeps running, without the backlight staying on](turn-tablet-screen-off-while-it-keeps-running.md) | TB336FU | On Android 15 and later: `cmd display power-off` |
| [Android asks twice for permission when Chrome for Linux shares once](two-capture-dialogs-one-chrome-share.md) | CPH2343, TB710FU | In the portal: keep the first capture for 10 seconds and hand it over |

## Picture on the device

If your app shows several windows or pictures of its own, such as a Linux display or a remote desktop, three pages belong together:

- [Give each window a layer of its own](anativewindow-lock-slow-use-surface-layers.md), so that the CPU doesn't combine them for every frame.
- [Take over the app window's own surface](surfaceview-app-uses-extra-window-buffers.md), so that Android doesn't keep several full-size
  buffers that nobody sees. Full screen and split screen, and some floating windows, still need one transparent buffer to receive touches.
- [Keep the number of layers small](surfaceflinger-client-composition.md). The display hardware can show only a few directly, and the GPU
  combines the rest.

| Symptom | Devices | Fix |
|---|---|---|
| [The whole window gets brighter while an HDR video plays](hdr-video-brightens-whole-window.md) | TB710FU | In the app: report a current ratio of 1.0 |
| [Chrome's text is blurry on a monitor while Firefox is sharp](blurry-window-surfacecontrol-destination-frame.md) | TB710FU | In the app: place the layer with a position and a crop |
| [Black blocks and old frames in Chrome for Linux](black-blocks-old-frames-missing-acquire-fence.md) | TB710FU, SM-X610 | In the compositor: pass on the buffer's fence |
| [The camera preview is a quarter turn out, or an app gets the wrong screen size, while a monitor has focus](screen-size-and-rotation-follow-focused-screen.md) | YLE-W09 | In the app: ask through a window context (not confirmed). **Workarounds for users:** click a window on the tablet (not tried) |
| [`dumpsys SurfaceFlinger` shows `CLIENT` for a window](surfaceflinger-client-composition.md) | CPH2343, SM-S731B, SM-X610, TB336FU, YLE-W09 | Compare layer order with a native app. Check for extra fills under the content or a buffer that needs rotating |
| [Some frames submitted in time never appear](frames-dropped-acquire-fence-still-pending.md) | TB522FU (LDY-AN00 for timing comparison only, cause unknown) | If the fence is still pending near the deadline, target the next refresh. Compare skipped frames and gaps between updates at 6 and 2 ms |
| [A `SurfaceView` app uses 30–90 MB of graphics memory per window that nobody sees](surfaceview-app-uses-extra-window-buffers.md) | TB336FU, YLE-W09 | In the app: take the window's surface with `takeSurface()` |
| [Small CPU updates to an `AHardwareBuffer` take 3.5 ms](ahardwarebuffer-cpu-writes-slow-write-often.md) | CPH2343 | In the app: allocate it with `CPU_WRITE_RARELY` |
| [Drawing a window with `ANativeWindow_lock` costs 6–10 ms of CPU per frame](anativewindow-lock-slow-use-surface-layers.md) | CPH2343, PKM110 | In the app: give each window its own `ASurfaceControl` layer and copy only what changed |
| [A window that redraws every frame costs far more GPU time](window-buffers-uncompressed-more-gpu-work.md) | PKM110, TB710FU | In the compositor: allocate compressed buffers and send their modifier |
| [A small floating window dims the whole screen](floating-window-dims-whole-screen-screenbrightness.md) | Not recorded | In the app: set `screenBrightness` only at full screen (not tested on a device) |
| [A Vulkan program in `MAILBOX` mode runs at a tenth of its speed](vulkan-mailbox-ten-times-slower-buffers-return-late.md) | TB710FU, CPH2343 | In the Vulkan window-system layer: create at least 7 images, and hand out those the display still holds last |
| [OpenGL ES draws black without an error after a uniform lookup without a context](gl-black-uniform-location-without-context.md) | TB336FU | In the app: look up locations while the context is current |

See also [refresh rates and monitors](../../hardware/displays/README.md) and [video](../video/README.md). Mirroring over adb that
stays black with a NullPointerException is [a Samsung page](../../devices/samsung/samsung-nullpointerexception-getdisplayinfo-shell-tool.md),
and MagicOS has [mirroring faults of its own](../../devices/honor/README.md).
