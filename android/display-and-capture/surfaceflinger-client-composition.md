---
devices: [CPH2343, SM-S731B, SM-X610, TB336FU, YLE-W09]
component: SurfaceFlinger and the hardware composer
status: workaround-tested
---

# dumpsys SurfaceFlinger shows CLIENT: why Android draws a window on the GPU although its buffer is fine

📱 OPPO CPH2343 · Android 13 (ColorOS 13) · Adreno 619<br>
📱 Samsung SM-S731B · Android 17 · Xclipse 940<br>
▤ Samsung SM-X610 · Android 16 (One UI 8.5) · Mali-G68<br>
▤ Lenovo TB336FU · Android 15 (ZUI 17) · MediaTek MT6835 · Mali-G57<br>
▤ Honor YLE-W09 · Android 16 and 17 · Snapdragon 8 Gen 5 · Adreno 829

- **Symptom:** `dumpsys SurfaceFlinger` lists your window as `CLIENT`, so the GPU combines it with the
  rest of the screen, although your app supplies a buffer that the display hardware could show.
- **Cause:** often not your buffer. The device may do this for every app, for floating windows, on an idle
  screen, or because the display hardware can't rotate one more layer.
- **Fix:** in the app: compare with a native app in the same position. If that is `CLIENT` too, there is
  nothing to fix in yours. If only yours is, and only in one orientation, rotate the buffer before you post it.

`DEVICE` means that the display hardware reads the layer directly. Android's
[Hardware Composer overview](https://source.android.com/docs/core/graphics/hwc) explains the split.
Neither label says how your app drew the contents of its buffer.

## What to do

**Compare with a native app first,** such as Android's Settings, in the same place and orientation:

| Pattern | Meaning |
|---|---|
| Every app is `CLIENT`, even the launcher | The device works this way (TB336FU) |
| Only floating windows are `CLIENT`, native ones too | The system's window shadows and outlines (SM-S731B) |
| The lowest two layers are `DEVICE`, everything above them is `CLIENT` | The display hardware refused one layer, and all above it follow. Use fewer layers under your content (SM-X610) |
| `CLIENT` only while nothing changes on the screen | A power saving: the idle screen is combined once and reused (CPH2343) |
| Yours is `CLIENT` in one orientation, native apps aren't | Your buffer needs rotating: go on below |

**If rotation is the reason** and your app posts its own buffers:

1. Read `getBufferTransformHint()` from the window's root surface (Android 12L, API 32, or later).
2. Give your buffer the inverse transform. For a quarter turn, swap its width and height.
3. Listen for changes of the hint, and post the buffer again when it changes.

Don't derive this from the display's rotation. That squeezed the picture on a tablet whose natural
orientation is landscape.

## How to check

Capture `adb shell dumpsys SurfaceFlinger` at least three times for each case, a second or two apart.
Cover both orientations, a full-screen and a floating window, and a screen that keeps changing as well as
an idle one. Read the hardware composer's own section too. On Qualcomm devices it lists the display pipes
and a `GPU_TARGET` row, and on Samsung devices it can give the reason, such as
`resource is not assigned`.

## Details

**CPH2343: the hardware doesn't rotate.** Chrome was compared in native Android and in a Linux environment
on the same moving page. Native Chrome used display pipes in both orientations. Chrome for Linux used them
in portrait, but in landscape the whole frame fell back to the GPU. It supplied a 2148 × 960 buffer marked
`ROT_90`, while native Chrome supplied 962 × 2150 buffers that were already rotated. Firefox for Linux
showed the same split.

**CPH2343: idle screens.** In portrait, after more than ten seconds without a change, the scene moved to
the GPU target. Single readings on this phone had earlier differed ten seconds apart.

**SM-S731B: one rotator for two layers.** In landscape, the Linux window's picture already used the only
rotator. The transparent layer above it, which exists to
[receive touches](../../devices/samsung/samsung-one-ui-floating-window-gets-no-taps.md), needed one too and fell
to the GPU. After that layer was rotated in advance, as described above, every layer showed `DEVICE` in
both landscape orientations and in portrait.

**SM-S731B: floating windows.** A floating Linux window was `CLIENT`, and so was a floating Settings
window. A full-screen window under them stayed `DEVICE`.

**SM-X610: one refused layer takes the rest with it.** The hardware showed only the two lowest layers. From the
first layer it refused, everything above went to the GPU. The refused ones were thin strips of colour, 1 or 2
pixels wide, and a second background fill. So a native app can be `DEVICE` only because its layer is the lowest.

The remedy in the app was one opaque fill under the content and no strips: a gap of up to 4 pixels at the edge
is left alone, and larger free areas are drawn by a layer *above* the content. In Chrome for Linux on 4 December
2026, fast scrolling went from 31–37 to 47–63 frames per second, and GPU load from 72–78% to 27–32%. Native
Chromium reached 60 and 86. Floating windows stay `CLIENT`, because One UI adds a colour layer of its own.

**TB336FU: everything.** All layers were `CLIENT`, in the stock launcher too, with Night Light off, on and
off again. With five visible layers, the display section reported one committed layer.

**YLE-W09: desktop mode.** With about five floating windows, which carry shadows, every layer was
`CLIENT`. Combining the screen kept the GPU busy for about 60% of the time. Android counted about 11,000
frames that missed their time because of the GPU, and an app's video conversion waited about 9 ms per frame
behind that work.

With an external monitor, both screens were `CLIENT` throughout: 28 layers on the tablet at 90 Hz and 14 on the
monitor at 60 Hz. SurfaceFlinger then used about 48% of the GPU.

## Tested on

- 📱 CPH2343 on 10 and 14 December 2026, with three matching captures for each Chrome case. Native apps
  weren't captured on an idle screen.
- 📱 SM-S731B and ▤ TB336FU on 10 December 2026.
- ▤ YLE-W09 in desktop mode on 21 October 2026, and with a monitor on 23 October, without a native app for
  comparison.
- The rotation remedy was tested on a transparent layer: on the SM-S731B, and in portrait on the YLE-W09,
  where that layer became `DEVICE`. On 10 December 2026, picture layers were rotated too, while the GPU copied them: all four
  rotations were `DEVICE` on both devices. Pictures shown without a copy, such as Chrome's and Firefox's, weren't covered, because
  rotating them would add one.
- ▤ Lenovo TB522FU, also with ZUI, showed `DEVICE` for every layer in one contributed capture, a Linux
  terminal included. So the TB336FU's behaviour isn't common to all ZUI devices.
- These captures show which path was chosen. Power wasn't measured, and nothing here points to a driver
  fault or shows that another buffer format would help.

**Also searched as:** freeform
