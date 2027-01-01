---
devices: [YLE-W09]
component: Mesa Zink's presentation layer (Kopper) on X11
status: workaround-tested
---

# Chromium apps scroll slowly on X11 because Mesa Zink copies every frame

▤ Honor YLE-W09 (MagicPad 4) · Adreno 829, Qualcomm's driver

- **Symptom:** a Chromium-based desktop app scrolls more slowly under X11 or Xwayland than under
  Wayland, and uses about twice the CPU for each frame.
- **Cause:** the app reads its window every frame. After three reads, Kopper starts copying each whole
  frame in case a later read needs it, though these reads never do.
- **Fix:** in Mesa: count only the reads that a saved copy would serve. No upstream fix is known.
  - **Workarounds for users:** start the app on Wayland.

## What to do

- **In Mesa,** leave these reads out of
  [Kopper's readback counter](https://gitlab.freedesktop.org/mesa/mesa/-/blob/mesa-26.0.8/src/gallium/drivers/zink/zink_kopper.c#L985-998):
  - reads that the current image can serve;
  - reads from an image the app still holds;
  - reads made before a new swapchain has presented its current image. Otherwise a few resizes turn the
    copies on for the rest of the run.
- **When you turn copies on** after a frame has been presented, mark each new copy as needing an update.
  Otherwise the first read can return pixels from a buffer that nobody has written. This step comes from
  [Mesa commit `acd939b2`](https://gitlab.freedesktop.org/mesa/mesa/-/commit/acd939b2b3f36637389bd31a174996e3eb32f0f8).
- **As a user,** start the app with `--ozone-platform=wayland`.

xp's Mesa has these changes and keeps the original threshold of three reads.

## How to check

Count the full-frame `vkCmdCopyImage` calls while the app scrolls, and how many reads are served from a
copy. Copies on nearly every frame that nothing reads are this fault.

If the copies show up as Present completions of Xwayland instead, see
[the compositor selection](../../linux/x11-and-wayland/xwayland-copies-frames-compositor-selection-owned.md).

To test a change, use an app that reads the current image, one that needs an older image, and one that
switches between them after the swapchain is recreated. Check the pixels it reads and what stays on
screen, because fetching an older image can briefly show it again.

## Details

| One scrolling trace | Count |
|---|---:|
| Frames presented | 3,000 |
| Reads of the window | 2,719 |
| Reads served by a saved copy | 0 |
| Full-frame copies, 3000 × 1722 | 2,717 |

A prototype turned only the copying on and off in one build, with identical swipes, twice each. Without
the copies, the app drew about 3,090 frames in 20 seconds instead of 2,490, CPU time fell from 19.6 to
14.6 ms a frame, and the GPU process's main thread from 62% to 31.5% of a core. Wayland took 9.6 ms a
frame, so the copies explain about half of the gap.

The final patch gave 14.1 to 15.6 ms. That comparison also included a change to how the window's size is
read, so it can't be credited to this patch alone.

An app that starts with direct reads and later needs older frames takes the slow path for its first
three such reads. In the readback tests the patched build returned no wrong frame. The unpatched one
returned a wrong frame after two of four swapchain recreations, which the marking of new copies
prevents.

## Tested on

- The ChatGPT desktop app, which uses ANGLE's OpenGL on [Mesa Zink](https://docs.mesa3d.org/drivers/zink.html)
  through Xwayland, with Mesa 26.0.8 and downstream changes. A stock or current Mesa was not measured.

**Patches from xp:** [zink-kopper-readback-copies-only-after-reads-that-need-one](<../../patches/mesa/zink-kopper-readback-copies-only-after-reads-that-need-one.patch>)

**Also searched as:** `zink_kopper_acquire_readback` · slow scrolling
