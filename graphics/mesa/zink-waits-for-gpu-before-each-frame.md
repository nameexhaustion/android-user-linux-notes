---
devices: [SM-X610]
component: Mesa Zink (Kopper) presentation
status: workaround-tested
---

# Firefox scrolls at 35–40 fps because Zink waits for the GPU before it presents each frame

▤ Samsung SM-X610 · Android 16 (One UI 8.5) · Exynos 1380 · Mali-G68

- **Symptom:** OpenGL programs run through Zink reach only about half the panel's rate on a proprietary
  Vulkan driver. Their render thread is mostly waiting, not computing.
- **Cause:** Zink switches on a synchronization workaround for drivers that aren't Mesa's own. Before each
  presentation it submits an empty batch and waits on the CPU until the GPU has finished.
- **Fix:** partial. Mesa 26.2 skips the wait on Qualcomm's proprietary driver. For Arm's, skip it in Mesa
  yourself, but only if your window system integration passes a fence to the compositor.

## What to do

For people who build Mesa: in `init_driver_workarounds()` in `zink_screen.c`, set
`driver_workarounds.implicit_sync` to false for your driver.

**This is safe only if** the Vulkan driver or the layer above it hands the compositor an acquire fence with
each buffer, or waits by itself. Otherwise the compositor can show unfinished frames. xp's patch clears the
flag only when it recognizes xp's own Vulkan layer.

## How to check

Record a [Perfetto](https://perfetto.dev/docs/) trace while you scroll. With this fault the render thread
spends much of each frame in `vkWaitForFences`, just before `vkQueuePresentKHR`. In Firefox the thread is
called `Renderer`.

## Details

The wait is in `kopper_present()`, and `init_driver_workarounds()` switches it on for every driver not in
its list of exceptions.

| Mesa | Drivers without the wait |
|---|---|
| [26.0.8](https://gitlab.freedesktop.org/mesa/mesa/-/blob/mesa-26.0.8/src/gallium/drivers/zink/zink_screen.c), 26.1.0 | Mesa's own Vulkan drivers |
| [26.2.0](https://gitlab.freedesktop.org/mesa/mesa/-/blob/mesa-26.2.0/src/gallium/drivers/zink/zink_screen.c), 26.2.5 | also Qualcomm's proprietary driver |

On the main branch of 22 December 2026, Arm's proprietary driver still isn't among them.

In Linux Firefox the wait took 57% of the render thread's time. With Mesa 26.0.8 in a floating window:

| Firefox in a floating window | Frames per second |
|---|---:|
| Linux, with the wait | 35.5–40.3 |
| Linux, without the wait, first build | 63.3–69.3 |
| Linux, without the wait, final build | 57–58.3 |
| Native Android version | 86.5–86.9 |

In full screen, Linux Firefox without the wait ran at 60.1 and 89.8 fps in two runs. The rest of the
difference has other causes, such as
[layers composed by the GPU](../../hardware/displays/covered-layers-slow-window-composition.md).

Linux Chrome had a similar wait of its own on this tablet's 5.15 kernel, which lacks a fence interface that
arrived in Linux 6.0. It ran at 30 fps in a floating window, and that isn't fixed.

## Tested on

- ▤ Samsung SM-X610, kernel 5.15, 90 Hz panel, 4 December 2026, Firefox 161 on Wayland with Mesa 26.0.8.
- X11 programs still wait in xp's Vulkan layer.
- Other proprietary drivers weren't timed. That they are affected follows from the source.

## References

- Mesa: [commit d269471a](https://gitlab.freedesktop.org/mesa/mesa/-/commit/d269471a307a), 28 October 2026, removes the same wait on NVIDIA's proprietary
  driver, for X11 only ([merge request 45723](https://gitlab.freedesktop.org/mesa/mesa/-/merge_requests/45723)). It keeps the wait on Wayland, "since the
  compositor reads the buffer".

**Patches from xp:** [zink-no-implicit-sync-wait-under-xp-vk](<../../patches/mesa/zink-no-implicit-sync-wait-under-xp-vk.patch>)

**Also searched as:** slow scrolling · low fps
