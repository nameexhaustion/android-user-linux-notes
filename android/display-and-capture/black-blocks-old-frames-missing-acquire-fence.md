---
devices: [TB710FU, SM-X610]
component: Compositors that pass a Linux client's dma-buf to SurfaceControl
status: workaround-tested
---

# Black blocks and old frames in Chrome for Linux when its buffers go to Android without a fence

▤ Lenovo TB710FU · Android 16 · Adreno 750<br>
▤ Samsung SM-X610 · kernel 5.15 · Mali-G68

- **Symptom:** when you scroll, resize or switch tabs, black rectangular blocks appear in the page, or the
  previous picture comes back for a moment.
- **Cause:** the screen shows a frame that the GPU is still drawing. Chrome hands over the buffer at once
  and leaves a fence inside the dma-buf for the compositor to wait on. Android's compositor, SurfaceFlinger,
  never looks there.
- **Fix:** in the compositor: take the fence out of the dma-buf and pass it on as the layer's acquire fence.
  On kernels before 6.0, let Chrome see the real kernel version.

![Eight frames of a browser being scrolled and then switched to another tab. With the fence ignored, frame 2 has black blocks and frame 4 shows the old tab again. With the fence passed on, every frame is whole and current.](assets/missing-fence.svg)

*Illustration. The page, the blocks and the order of the frames are invented. An old frame lasted one screen refresh.*

## What to do

This applies to a Wayland or X11 server on Android that puts client buffers straight into Android layers.

1. For each buffer that arrives without a fence of its own, call `DMA_BUF_IOCTL_EXPORT_SYNC_FILE` on the
   dma-buf with `DMA_BUF_SYNC_READ`. That returns the fences of whoever is still writing. It needs Linux 6.0.
2. Pass the result to `ASurfaceTransaction_setBuffer` as the acquire fence.
3. If the call fails, as it does on older kernels and on memory that isn't a dma-buf, show the frame without a fence.
4. **Report the phone's own kernel version to Linux programs.** Chrome decides by that number alone.
   From 6.0 on it relies on the fence in the buffer. Below 6.0 it waits for its GPU before handing over
   a frame. An environment that claims 6.8 on a 5.15 kernel gets neither.

## How to check

Export the fence as in step 1 and see whether it has already signalled when the frame arrives. If many
haven't, the screen can show unfinished frames.

To find old frames afterwards, record a slow, steady scroll with `adb shell screenrecord` and compare the mean
brightness of a few areas from frame to frame. A jump of more than 8 levels (of 255) that goes back within 0.3
seconds is an old frame. For a different fault, on one tablet, this found 1,163 in 1,756 frames before a fix, and
none in 1,885 and 1 in 1,315 after it.

Black flashes have another common cause: [a buffer reused while it is still on the screen](#black-flashes-from-a-buffer-that-comes-back-too-early).

## Black flashes from a buffer that comes back too early

Give a buffer back to the program only when the display has finished with it. The usual sign for that, the previous
release fence in the transaction's `OnComplete` callback, is often missing: for about 8% of Chrome's buffers on the
TB710FU. A missing fence doesn't mean that the buffer is free.

- **Android 16 (API 36) and later:** set the buffer with `ASurfaceTransaction_setBufferWithRelease`. Its callback comes
  when the display is done with that very buffer. Use it for your own copies as well as for the program's buffers.
- **Before Android 16:** only `OnComplete` is available. No better way was found.

On the TB710FU, Chrome showed 21–28 black flashes in 30 seconds before this change. Afterwards there were none while
typing, and two when the window was resized.

## Details

On the TB710FU, 2,674 of 4,096 Chrome frames arrived while the GPU was still drawing. After the change, the
black blocks and the old frames were gone, with Chrome drawing on the GPU, and scrolling stayed smooth.

Zink, Mesa's OpenGL driver on top of Vulkan, leaves its fences in the dma-buf in the same way.

On the SM-X610, the environment had reported kernel 6.8. Chrome tried to leave its fence in the buffer, the
5.15 kernel refused, and Chrome sent the unfinished frame anyway. Menus and new tabs showed black rectangles
and flashes. They went away once Chrome saw a version below 6.0.

## Tested on

- Chrome for Linux in xp, which shows Linux windows as SurfaceControl layers, in October 2026. The results
  were judged by eye.
- Ordinary Android apps could use both fence calls on graphics buffers on the TB710FU. Other devices may
  refuse them.
- Explicit fences in the Wayland protocol (`wp_linux_drm_syncobj_v1`) avoid the problem in another way. They
  weren't tested.

## See also

[Frames dropped because their fence is still pending](frames-dropped-acquire-fence-still-pending.md), once the fence is passed on.

## References

- Chromium: [wayland_buffer_manager_host.cc](https://chromium.googlesource.com/chromium/src/+/refs/heads/main/ui/ozone/platform/wayland/host/wayland_buffer_manager_host.cc)
  (`CheckImportExportFence`) counts on passing fences through dma-bufs only from Linux 6.0.

**Also searched as:** `DMA_BUF_IOCTL_IMPORT_SYNC_FILE` · implicit sync · black tiles · stale frame · uname
