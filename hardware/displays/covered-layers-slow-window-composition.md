---
devices: [TB522FU, SM-X610]
component: SurfaceFlinger layer composition
status: workaround-tested
---

# Scrolling is slow with several windows open because the GPU also draws covered layers

▤ Lenovo TB522FU · Android 17 (ZUXOS) · Snapdragon 8 Elite · Adreno 830<br>
▤ Samsung SM-X610 · Android 16 (One UI 8.5) · Exynos 1380 · Mali-G68

- **Symptom:** the panel refreshes at full speed, but as few as a third of the frames are new. It
  gets worse with every open window, or affects just one app's floating window.
- **Cause:** Android's compositor draws the windows with the GPU, including background layers that are
  completely covered. An extra layer can also push an app's content off the display hardware's
  overlays.
- **Fix:** partial. In the app: hide background layers that are fully covered, and use as few layers per
  window as possible.
  - **Workarounds for users:** close or minimize windows.

## What to do

1. Hide a background fill once opaque content covers it on screen. Restore it on resize until the new
   content is in place.
2. For uncovered edges, use one fill layer under the content instead of separate strips. On the SM-X610
   strips of one or two pixels were enough to lose the overlay. Treat a margin of up to 4 pixels as
   covered.
3. Expect a limit. With eight stacked windows on the TB522FU no fix was verified.

## How to check

The last section of `adb shell dumpsys SurfaceFlinger` lists each layer's composition type for each
display. `DEVICE` means an overlay and `CLIENT` means the GPU. On the Samsung tablet,
`cat /sys/kernel/gpu/gpu_busy` shows the load. With this fault the app's own frames are ready on time,
and the compositor misses its deadline.

## Details

### Lenovo TB522FU: too much stacked area

The desktop was 3,840 × 2,560 pixels, and the GPU composed every layer. The useful measure is the area of
all layers added up, in screens. About 12 screens held 120 Hz, and about 18 gave roughly 80 fps.

| Test (two 12-second runs) | Stacked area | Compositions per second | Missed GPU deadlines per second |
|---|---:|---:|---:|
| Four simple windows | 16.5 screens | 90.8, 90.3 | 57.9, 58.9 |
| Same, covered fills hidden | 11.3 screens | 119.7, 119.7 | 0.2, 0 |
| Four mixed windows | 17.6 screens | 81.1, 81.3 | |
| Same, covered fills hidden | 14.0 screens | 97.1, 100.1 | |
| Native Chrome windows and one active Linux window | 16.2 screens | 91.7, 89.4 | |

One window updated at 120 Hz in these tests. With eight windows and a scrolling page, a new frame appeared
every 25 ms in the median, about 40 per second, and about 51 GPU deadlines per second were missed.
Changing only the surface format didn't help.

### Samsung SM-X610: only the lowest layers get overlays

The Exynos display hardware took only the two lowest layers. From the first layer it refused, everything
above went to the GPU. A test client used no GPU time on an overlay and 77–88% without one. An app in a
floating window always goes through the GPU on One UI, because the system adds a colour layer of its own.

| Linux Chrome on the SM-X610 | Scripted scrolling | Swipes | GPU load |
|---|---:|---:|---:|
| Before | 31–37 fps | 33–34 fps | 72–78% |
| One fill layer under the content | 50–78 fps | 51–72 fps | 25–33% |
| Final version | 47–59 fps | 58–63 fps | 27–32% |

An earlier comparison, before any change, included Android's own browsers:

| Browser on the SM-X610 | Scripted scrolling | Swipes |
|---|---:|---:|
| Firefox for Android | 60 fps | 69–89 fps |
| Brave for Android | 60 fps | 86 fps |
| Linux Chrome | 26–34 fps | 27–36 fps |
| Linux Firefox | 26 fps | not tested |

Two other causes were found on this tablet. Linux Firefox also
[waited for the GPU before each frame](../../graphics/mesa/zink-waits-for-gpu-before-each-frame.md). The
panel's drop from 90 to 60 Hz came from xp itself, which took scrolling at 30 fps for a video and asked
for 60 Hz. xp now ignores uncertain video for three seconds after input. The slow scrolling also
appeared at a steady 90 Hz.

## Tested on

- ▤ Lenovo TB522FU in Desk mode on Android 17. The four-window tests used a prototype.
- ▤ Samsung SM-X610, 90 Hz panel, 3 and 4 December 2026.
- The compositor's rate and an app's scrolling rate are different measurements. Compare each only within
  its own table.

**Also searched as:** HWC · CLIENT composition · 40 fps · desktop mode
