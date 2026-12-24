---
devices: [TB710FU]
component: Display hardware path for extended-range layers at 60 Hz
status: observed
---

# Full-screen HDR video turns the screen grey, or half bright and half grey, on the Lenovo TB710FU

▤ Lenovo TB710FU · Android 16 · Snapdragon 8 Gen 3 · Adreno 750

- **Symptom:** while an HDR video plays in an app that fills the screen at 60 Hz, the screen looks grey, or
  its left half is bright and its right half grey. The grey is a tint: the video stays visible through it.
  When the whole screen is grey, the black bars around the video are grey too, and highlights don't get brighter.
  Screenshots look right.
- **Cause:** not established. It appears when the display hardware, not the GPU, shows the app's
  extended-range layer.
- **Fix:** in the app: don't ask for 60 Hz while such a layer fills the screen. The picture is correct at
  144 Hz. None is known that keeps the video full screen at 60 Hz.
  - **Workarounds for users:** play the video in a window.

![The same HDR video twice. In full screen at 60 Hz, the left half is too bright and a grey tint covers the right half, with the video still visible through it. In a window or at 144 Hz, the whole picture shows.](assets/fullscreen-hdr-grey.svg)

*Illustration. The scene, and the shade and strength of the tint, are invented. That the video stayed visible
through the grey is from memory; the notes made at the time only say "grey".*

## What to do

**If you develop the app:** don't ask for 60 Hz while an extended-range layer fills this screen. The cost
is power, and 60 fps video is less even at 144 Hz.

**If you watch:** play the video in a window.

## How to check

A screenshot can't show this fault, so look at the panel or photograph it. Then run
`adb shell dumpsys SurfaceFlinger` during the video and find the app's layer. `DEVICE` means that the
display hardware shows it, and `CLIENT` that the GPU does.

## Details

**What was seen.** The app's window was one layer with 16-bit floating-point pixels (FP16) in an
extended-range colour space.

| State | Layer shown by | Picture |
|---|---|---|
| Full screen, 60 Hz | Display hardware (`DEVICE`) | Grey, or half bright and half grey |
| Full screen, 144 Hz | GPU (`CLIENT`) | Correct |
| In a window | GPU (`CLIENT`) | Correct |

**What was tried** in full screen at 60 Hz:

| Change | Result |
|---|---|
| Full range instead of extended range in the layer's data space | The grey is gone, but the picture is boosted too much |
| Qualcomm's compressed buffer layout (UBWC) instead of a linear one | The same grey |
| BT.2020 colours with the PQ curve instead of BT.709 with extended range | Still grey, and stronger: pale colours, light grey black bars |
| Always offering Chrome the screen's extra brightness | The same grey |

**What this suggests.** The fault follows the hardware path, and screenshots, which don't use it, are
right. So the display hardware or its driver probably mishandles this kind of layer. That is an inference:
nobody has looked inside that path. A second tablet that mirrored this screen showed dark black bars and full
colours at the same moment, which also points to a fault after the picture is made.

**Why it can stop at the middle.** The display hardware splits this screen into two halves of 1600 pixels
("dual pipe"). Two mixers build the picture, and two hardware pipes feed each one, so four pipes each draw a
strip of 800 pixels. A fault in one half's pipes or mixer would stop exactly at the middle. That is still an
inference: the split was recorded while the whole screen was grey, not while only half was.

In that capture:

- All four pipes had the same format, colour space and range, so the listed settings don't show a difference
  between the halves.
- The layer was FP16 with BT.709 colours, a gamma 2.2 curve and extended range.
- Android had raised the screen to 368 nits, with ordinary white at 139 nits. So it did ask for the extra
  brightness that wasn't visible.

The display software disagreed with itself in that capture: one part said HDR and another SDR. That isn't the
cause, because with PQ both said HDR and the grey was stronger.

Two ideas are untested: showing the video as a layer of its own in a 10-bit video format, and describing
the layer as SDR.

**A separate observation:** during HDR, the screen also turned grey each time it switched between 60 and
144 Hz.

## Tested on

- The state of the display hardware was read on 23 December 2026 with `dumpsys SurfaceFlinger`, while the whole
  screen was grey. The PQ and extra
  brightness rows come from photos of the panel on the same day; the whole screen was grey in each. What
  decides between the two forms of the fault isn't known.
- Chrome for Linux in xp, which shows Linux windows as Android layers, in October 2026. The
  grey was judged by eye. The record says which hardware showed the layer in a window and at 144 Hz, and only
  implies that the picture was right there.
- Native Android video players and other HDR apps weren't compared.
- The page around the video [getting brighter](../../android/display-and-capture/hdr-video-brightens-whole-window.md)
  is a different fault, with a known fix.
- Without HDR content, an extended-range layer can make this tablet
  [dim the window and flash as menus open](lenovo-tb710fu-dims-hdr-capable-windows.md).

**Also searched as:** layer mixer · `LM_Split` · HDR grey screen · gray screen · `RGBA_FP16` · Chrome HDR
