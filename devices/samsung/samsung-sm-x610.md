---
kind: device
model: SM-X610
---

# Samsung SM-X610: known problems and fixes

▤ Samsung SM-X610 · Android 16 (One UI 8.5) · Exynos 1380 · Mali-G68 MC5, Arm driver r38p1

Sold as the [Galaxy Tab S9 FE+ (Wi-Fi)](https://www.samsung.com/in/support/model/SM-X610NLGAINU/).

## Quirks of this device

Worst first. None of these is known to be this tablet's alone.

| Problem | Fix |
|---|---|
| [Chrome and Firefox for Linux open black windows](../../graphics/mali/chrome-firefox-black-windows-dynamic-state.md) | In a layer above the driver: hide the extension from Zink. **Workarounds for users:** start Chrome with `--use-angle=vulkan` or `--disable-gpu` |
| [Screen mirroring stays black](../../graphics/video-codecs/hevc-encoder-no-memory-at-high-refresh-rate.md) at full size and refresh rate | In the app: check size and frame rate together, and fall back. **Workarounds for users:** choose a smaller size or a lower frame rate |
| [Black blocks and old frames in Chrome for Linux](../../android/display-and-capture/black-blocks-old-frames-missing-acquire-fence.md) | In the compositor: pass the buffer's fence on |
| [The panel drops from 90 to 60 Hz while you scroll a page with no video](../../hardware/displays/scrolling-mistaken-for-video.md) | Just after input, don't infer video from regular frame timing alone |
| [Scrolling is slow with several windows open](../../hardware/displays/covered-layers-slow-window-composition.md) | Partial, in the app: hide fully covered layers. **Workarounds for users:** close or minimize windows |
| [Firefox for Linux scrolls at 35–40 fps](../../graphics/mesa/zink-waits-for-gpu-before-each-frame.md) | In Mesa: skip the wait for Arm's driver, only if the compositor gets a fence |
| [A transparent caption turns black](../../android/windows-and-input/transparent-caption-turns-black.md) in DeX | In the app: don't ask for a transparent caption |
| [OpenCL doesn't load in a native program](../../android/app-sandbox/opencl-library-not-accessible-for-namespace.md) | In the program: load it with `android_load_sphal_library()` |
| [`dumpsys SurfaceFlinger` shows `CLIENT` for a window](../../android/display-and-capture/surfaceflinger-client-composition.md) | Check the layers under the window. Remove thin strips and combine background fills in maximized windows |
| [A black band shows where the soft keyboard opens or closes](../../android/windows-and-input/black-band-when-soft-keyboard-opens-or-closes.md) | In the app: shrink after the keyboard has arrived, grow before it leaves |

## Seen, not explained

| What was seen | Version | What is known |
|---|---|---|
| The top 38 pixels of an ordinary floating window are black, outside DeX too | Android 16 (One UI 8.5), 4 December 2026 | Something above the app draws it. Two days earlier another window didn't have it. [Details](../../android/windows-and-input/transparent-caption-turns-black.md#floating-windows-outside-dex) |
| `/dev/dri/renderD128` isn't the GPU | Android 16 | It belongs to the display controller. The GPU is `/dev/mali0` |

## Not affected

- [Taps that pass through a floating window](samsung-one-ui-floating-window-gets-no-taps.md), seen on One UI 9
