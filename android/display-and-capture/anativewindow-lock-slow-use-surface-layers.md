---
devices: [CPH2343, PKM110]
component: Android native windows, ASurfaceControl and AHardwareBuffer
status: timing-tested
---

# Drawing a window with `ANativeWindow_lock` costs 6–10 ms of CPU per frame, even for a small change

📱 OPPO CPH2343 · Android 13 (ColorOS 13) · Snapdragon 695 · Adreno 619<br>
📱 OPPO PKM110 · Android 16 (ColorOS 16) · Dimensity 8350 · Mali-G615

- **Symptom:** an app draws its picture with the CPU, such as a terminal, a remote desktop or a Linux display server.
  Every frame costs several milliseconds, even if only a cursor blinks.
- **Cause:** the app combines all its windows into one picture on the CPU and posts it with `ANativeWindow_lock` and
  `ANativeWindow_unlockAndPost`. Which part of that takes the time for a small change wasn't measured.
- **Fix:** in the app: give each window, menu and popup an Android layer of its own with `ASurfaceControl`, and copy
  only what changed into its `AHardwareBuffer`. Small changes then took 0.5–0.9 ms.

## What to do

These native calls need Android 10.

1. Create a root layer on the window's surface with `ASurfaceControl_createFromWindow`. Put a black colour layer at the
   bottom.
2. Create one child layer for each thing that moves or changes by itself: a window, a menu, a video.
3. Give each layer a ring of up to 4 buffers. Start with few, and add one only while the display holds the others.
   - Allocate them with `CPU_WRITE_RARELY`, `GPU_SAMPLED_IMAGE` and `COMPOSER_OVERLAY`. `CPU_WRITE_OFTEN`
     [costs 3.5 ms per update](ahardwarebuffer-cpu-writes-slow-write-often.md) on the CPH2343.
   - Use `R8G8B8A8`. A BGRA buffer
     [restarted the system UI](../../devices/lenovo/lenovo-tb710fu-bgra-buffer-restarts-system-ui.md) on a TB710FU.
4. For each buffer, remember what has changed since it was last written, and copy only that.
5. Send one `ASurfaceTransaction` per frame with the new buffers, positions, sizes, order and changed areas. Let Android do
   the scaling.
6. Reuse a buffer only after its release fence has signalled. Check the fence without waiting for it. If no buffer is
   free, skip this frame and try again at the next.
7. Call `ASurfaceTransaction_apply` on a thread of its own, in order. It took 1.0 ms on the CPH2343 and 1.8 ms on the
   PKM110 (medians).

If `ASurfaceControl_createFromWindow` fails, fall back to `ANativeWindow_lock`.

**Keep the number of layers small.** The display hardware can show only a few at once, and Android draws the rest on
the GPU. How many differs: an SM-X610 [managed two](surfaceflinger-client-composition.md). Hide layers that others cover:
[they cost time too](../../hardware/displays/covered-layers-slow-window-composition.md).

## How to check

- Time your drawing thread per frame for a small change. With this fault it takes nearly as long as a full redraw.
- `dumpsys SurfaceFlinger` lists your layers. `DEVICE` means that the display hardware shows the layer, and `CLIENT` that
  the GPU draws it. [`CLIENT` is often normal](surfaceflinger-client-composition.md): both phones used it while the soft
  keyboard was open. The app's CPU doesn't draw in either case.

## Details

Time on the drawing thread per frame, medians, with the same build in both modes:

| What is drawn | CPH2343, one picture | CPH2343, layers | PKM110, one picture | PKM110, layers |
|---|---|---|---|---|
| A small change, 2,300 pixels | 5.98 ms | **0.53 ms** | 10.10 ms | **0.85 ms** |
| Everything, 2.6 million pixels | 6.21 ms | **4.84 ms** | 7.28 ms | **3.92 ms** |
| A small picture enlarged 3× | 13.46 ms | **1.76 ms** | 11.98 ms | **1.61 ms** |
| `xfce4-terminal`, updates of 1–2 million pixels | 8.45 ms | **2.20 ms** | – | – |
| `xfce4-terminal`, full redraws | 27.3 ms | **4.05 ms** | – | – |

- **It saves CPU time, not frames.** Both ways reached 57–58 frames per second. Layers were about 1 fps slower on the PKM110,
  which wasn't looked into.
- A full redraw gains least, because copying the picture is nearly all that is left (4.55 of 4.84 ms on the CPH2343).
- Both phones showed the layers with the display hardware, also when it had to enlarge them.
- At most 3 of 340 frames found no free buffer.
- The two ways differed by at most 2 of 255 per colour. Android smooths an enlarged picture, which looks softer than
  repeating pixels.
- A program that draws with the GPU needs no copy at all if it draws straight into the layer's buffer.

A `SurfaceView` alone doesn't avoid the window's own buffers:
[30–90 MB per window](surfaceview-app-uses-extra-window-buffers.md) can remain that nobody sees.

## Tested on

- xp's Linux display on the CPH2343 and PKM110, 29 September 2026, with a test program that redraws on every frame, and
  `xfce4-terminal` on the CPH2343.
- Power use wasn't measured.

**Also searched as:** software rendering · `wl_shm` · hardware overlay · buffer age · damage
