---
devices: [TB710FU, CPH2343]
component: "Vulkan MAILBOX presentation over SurfaceControl, buffer release"
status: timing-tested
---

# A Vulkan program in MAILBOX mode runs at a tenth of its speed when its buffers go straight to SurfaceFlinger

▤ Lenovo TB710FU · Android 16 · Snapdragon 8 Gen 3 · Adreno 750<br>
📱 OPPO CPH2343 · Android 13 · Snapdragon 695 · Adreno 619

- **Symptom:** a program without a frame limit is much slower when its own buffers are shown than when they are copied
  first. `vkmark` drew 910 frames per second instead of 17,692. Neither the CPU nor the GPU is busy.
- **Cause:** SurfaceFlinger returns a buffer only when a later transaction has replaced it, and the display may still be
  reading it then. With 5 images, almost none are free.
- **Fix:** in the Vulkan window-system layer: create at least 7 images, and hand out those that the display still holds
  last.

## What to do

This is for compositors, emulators and Vulkan layers that pass client buffers to `ASurfaceTransaction_setBuffer`.

1. **Create at least 7 images** for `MAILBOX` and `IMMEDIATE`, also if the program asks for fewer. `FIFO` was fine with
   3.
2. **Look at the release fence** from `ASurfaceTransactionStats_getPreviousReleaseFenceFd`. An image whose fence is
   still pending is waiting for the display. Hand out images without such a fence first.
3. **Don't take images in a fixed order.** That kept choosing the ones the display still held. The program's GPU work
   then waited for the fence, and all later frames waited behind it.

Do both. On the CPH2343 neither helped alone:

| Images | Choice | `vkmark`, frames per second |
|---|---|---|
| 5 | In order | 443–1,450 |
| 8 | In order | 891 |
| 5 | Display's last | 439–802 |
| 6 | Display's last | 4,530 |
| 7 | Display's last | 8,445 |
| 8 | Display's last | 8,478–8,812 |

**Expect trouble from programs that assume a small number.**
[Blender's Vulkan backend](../../linux/apps/blender-vulkan-crash-swapchain-images.md) crashed with 7.

## How to check

Time `vkAcquireNextImageKHR`, and also wait on the CPU for the release fence of the image it returns. Here the call
itself took 5 µs, which looked healthy, but the fence stayed pending for another 7 to 8 ms on average. With only 3
images the call blocked, for 7 to 13 ms.

## Details

On the CPH2343 at 60 Hz, a buffer that SurfaceFlinger showed directly came back 38 ms after it was submitted, with its
fence pending. A buffer that the compositor copied came back after 18 ms, with a fence that was done almost at once.

On the TB710FU, at 800 × 600:

| | Copied (BGRA) | Shown directly (RGBA) |
|---|---|---|
| 5 images, in order | 17,692 and 16,186 | 910 and 661 |
| 7 images, display's last | 18,378 and 18,002 | 20,654 and 20,796 |

## Tested on

- `vkmark` in xp, on 3 October 2026, with Turnip on the CPH2343.
- Programs that wait for each frame have a different problem with late buffers: see
  [Chrome and Electron drop frames](../../linux/x11-and-wayland/chrome-electron-drop-frames-buffer-released-late.md).

## References

- AOSP:
  [`surface_control.h`](https://android.googlesource.com/platform/frameworks/native/+/main/include/android/surface_control.h),
  on when the previous buffer is released

**Also searched as:** `VK_PRESENT_MODE_MAILBOX_KHR` · `ASurfaceTransaction_OnComplete` · swapchain image count
