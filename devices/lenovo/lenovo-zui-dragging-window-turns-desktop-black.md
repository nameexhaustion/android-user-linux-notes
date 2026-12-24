---
devices: [TB522FU]
component: ZUI's window drag, with an app that fills its window with black
status: workaround-tested
---

# Dragging a window by its caption turns the desktop around it black on Lenovo's ZUI

▤ Lenovo TB522FU · Android 17 (ZUXOS 2.5.10.028) · Snapdragon 8 Elite · Adreno 830, with an HDMI monitor

- **Symptom:** while you drag a floating window by the three dots at its top, the window looks right but the
  wallpaper and all other windows are black. They come back when you let go.
- **Cause:** during the drag, ZUI shows a copy of the window and parks the original outside the screen. A
  plain black area behind the original's content still covers the whole screen.
- **Fix:** in the app: make the `SurfaceView` translucent, and draw every solid background
  as a one-pixel buffer scaled to size instead of a colour layer.

![Four frames of a drag. In frame 9 the desktop is visible around the window. In frames 10 and 154 everything around it is black. In frame 155 the desktop is back.](assets/caption-drag-black.svg)

*Drawn from a recording: the frame numbers are the recorded ones, and the window in frames 154 and 155 has its
recorded size and one recorded position. The desktop, the app and the path of the drag are invented.*

## What to do

This matters to apps that place their own layers, such as a `SurfaceView` over a solid background.

1. Set the `SurfaceView` to a translucent format. Otherwise Android adds an opaque black background of its
   own, which can cover the screen in the same way.
2. Replace each colour layer in the window with a 1 × 1 buffer scaled to the rectangle you need. Changing
   only one isn't enough, because the next one shows instead.

The cost is that Android now blends the `SurfaceView`'s layer instead of treating it as opaque.

## How to check

Take `adb shell dumpsys SurfaceFlinger` during a drag. With this fault, a black `SOLID_COLOR` layer covers
the whole screen, although its window is parked outside it, and the wallpaper is missing from the list.

It doesn't happen on every drag. The most repeatable way was to turn on Desk mode with the monitor in Extend,
move the window to the monitor and drag it there.

## Details

**The first recording,** with Desk mode off, was made on the 3840 × 2560 tablet screen:

| | Rectangle |
|---|---|
| Moving copy of the content | (992, 321) to (3746, 2216) |
| Place where the original was parked | (3840, 2560) |
| Black area behind the original | (0, 0) to (3840, 2560) |

Three points outside the window were black from frame 10 to frame 154, 0.209 to 2.622 seconds into the
recording, and normal from frame 155.

**On the monitor,** the fault came with the size of ZUI's own container for the Desk. When the container was
exactly as large as the screen, the parked window's black area grew to the whole screen. When it was much
larger, drags were normal. A small test app without any Linux programs showed the same fault, so it doesn't
depend on them.

**The fix,** compared in layer traces of a real drag on the monitor:

| Build | Frames with the wallpaper visible |
|---|---:|
| Colour layers | 0 of 264 |
| Translucent `SurfaceView` and one-pixel buffers | 268 of 268 |

## Tested on

- Linux windows in xp, which shows them as Android layers, and a small test app, on 25 and
  26 November 2026.
- With the monitor unplugged, one drag of the test app was normal. On the monitor, the fault also appeared
  with no screen recording running.
- The fix wasn't tried on the TB710FU or TB336FU.

**Also searched as:** three-dot caption · drag window black · black desktop · SurfaceView background
