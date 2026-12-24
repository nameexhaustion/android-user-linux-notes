---
devices: [TB710FU]
component: SurfaceFlinger, extended-range layers
status: workaround-tested
---

# The whole window gets brighter while an HDR video plays

▤ Lenovo TB710FU · Android 16 · Adreno 750<br>
📱 OPPO PKM110 · Android 16 · Mali-G615, not affected

- **Symptom:** when an HDR video starts in a browser, the page around it becomes much brighter too.
  Android's status bar keeps its brightness.
- **Cause:** the app told Android the panel's possible HDR boost as the ratio of its current picture.
  Android then treats the window's normal white as a highlight and stops dimming it.
- **Fix:** in the app: report a current ratio of 1.0 when normal white in the buffer is 1.0, and use only the
  desired ratio to ask for more brightness.

![Two tablets play the same HDR video in a web page. On the left the page is glaring white next to a dimmer status bar. On the right it matches the status bar. The sun in the video is equally bright on both.](assets/hdr-page-too-bright.svg)

*Drawn from the values Android reported: white stands for 423 cd/m² and the grey of the status bar for 192. The page and the video are invented.*

## What to do

`setExtendedRangeBrightness(layer, currentBufferRatio, desiredRatio)`, and its NDK form, take two values
that are easy to confuse:

- **The current ratio** describes the buffer: how far its normal white was already scaled. It is 1.0 for
  a browser window where only the video goes above white.
- **The desired ratio** is a request for the panel's boost.

## How to check

Play an HDR video in a window and watch the page around it as the video starts. In
`adb shell dumpsys SurfaceFlinger`, the window's dimming ratio should drop below 1 during HDR.

## Details

The panel went from 192 to 423 cd/m², a boost of 2.2. The app had reported 3.69 for both values.

| Current ratio reported | The page around the video | The video's highlights |
|---:|---|---|
| 3.69 | too bright | bright |
| 2.2 | too bright | bright |
| 1.0 | normal, dimmed by 0.454 | unchanged |

On the PKM110 only the video became brighter, even with the old values. A correct picture on one device
doesn't show that the ratio is right.

## Tested on

- Chrome for Linux in xp, which showed the window as one extended-range layer. The page and the video
  were judged by eye in a side-by-side test. The cd/m² values are what Android reported.

**Also searched as:** HDR/SDR ratio · extended range
