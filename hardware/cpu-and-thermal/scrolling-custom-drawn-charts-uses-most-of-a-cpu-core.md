---
devices: [LDY-AN00]
component: Android's view renderer (hwui) and views that draw paths in onDraw
status: timing-tested
---

# Scrolling a page of custom-drawn charts uses most of a CPU core

📱 Honor LDY-AN00 · Android 17 (MagicOS 11) · MediaTek MT6993 · Mali-G1-Ultra · 120 Hz

- **Symptom:** an app uses little CPU while its page of charts stands still, but 80 to 95% of a core while you
  scroll it. The app's own code hardly shows up in a profile.
- **Cause:** Android draws every visible view again for each frame of the scroll, 120 times a second. For charts
  that means working out all their curves and lines again, although the charts themselves haven't changed.
- **Fix:** partial. In the app: give each chart view a hardware layer. That saved about 11 points of 83.

## What to do

In the constructor of the chart view:

```java
setLayerType(View.LAYER_TYPE_HARDWARE, null);
```

Android then keeps the chart as a texture and moves that while you scroll. It draws the chart again only after
`invalidate()`.

This helps only if the chart changes much less often than the page moves, such as once a second. Before you use it
widely, consider:

- **Memory:** each layer takes graphics memory for the view's full size.
- **Very large views:** a layer can't be larger than the GPU's largest texture. Leave the layer off for a chart that
  can grow very tall.
- **Charts scrolled out of sight:** their layers are still drawn again at each change. With one change a second,
  the CPU use at rest didn't rise. GPU use wasn't measured.

It didn't help a scrolling list of text rows without charts.

## How to check

1. Run `adb shell dumpsys gfxinfo <package> reset`, scroll for 30 seconds, then run
   `adb shell dumpsys gfxinfo <package>` for the frame times.
2. For the CPU time of each thread, compare `/proc/<pid>/task/*/stat` before and after. The work shows up in
   `RenderThread` and the main thread.
3. Install both versions in turn, more than once. Between two sessions, the same version differed by about 10 points.

## Details

CPU use in percent of one core, measured over 30 seconds each:

| Page | Without layers | With layers |
|---|---|---|
| Charts: whole app | 82.0–83.5 | 70.9–72.2 |
| Charts: `RenderThread` only | 37 | 27–29 |
| Charts: median frame | 8 ms | 5 ms |
| List without charts: whole app | 61.1–63.1 | 60.6–63.3 |

The share of late frames stayed the same, at about 0.1 to 0.2% with charts.

In a [simpleperf](https://developer.android.com/ndk/guides/simpleperf) profile without layers, turning paths into
shapes took about 9% of the render thread's time. The app's own Java took under 1% of the total. Most of the rest
was Android's ordinary work for each frame, which a layer doesn't remove.

## Tested on

- xp's system monitor on the LDY-AN00, 9 December 2026, in portrait. The two versions were installed alternately,
  twice each.
- Other devices and refresh rates weren't measured.

**Also searched as:** Canvas.drawPath · PathCurveTessellator · high CPU while scrolling
