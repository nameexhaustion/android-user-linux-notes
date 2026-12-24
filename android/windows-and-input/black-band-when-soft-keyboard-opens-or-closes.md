---
devices: [SM-X610, TB710FU]
component: Apps that resize a SurfaceView for the soft keyboard
status: workaround-tested
---

# A black band shows where the soft keyboard opens or closes

▤ Samsung SM-X610 · Android 16 (One UI 8.5) · Mali-G68<br>
▤ Lenovo TB710FU · Android 16 · Adreno 750

- **Symptom:** when the keyboard slides in or out, the strip it covers is black for a moment.
- **Cause:** Android reports the keyboard's final height *before* the animation starts. The app shrinks its surface at
  once, and the window's background shows. On closing, the space is free before the app has drawn it.
- **Fix:** in the app: shrink the surface after the keyboard has arrived, and grow it before the keyboard leaves.

![Eight numbered frames of a chat app in which the keyboard opens. When the app shrinks at once, its lower half is black in frame 2 until the keyboard arrives. When it shrinks last, there is no black.](assets/keyboard-black-band.svg)

*Illustration of the keyboard opening over a floating window. The 250 ms are from recordings on the TB710FU. The app
and the other frames are invented.*

## What to do

This matters for content that is slow to draw at a new size: a game, a video, a remote screen.

| Moment | What to do |
|---|---|
| The keyboard opens | Keep the old size in `WindowInsetsAnimation.Callback.onStart`. Resize once in `onEnd`. The keyboard covers the content meanwhile |
| The keyboard opens over a floating window | There may be no animation at all. The keyboard appeared about 250 ms after its height was reported. Wait 400 ms, then resize |
| Your app closes the keyboard | Grow the surface first, wait until a frame of the new size is on its way (at most 200 ms), then hide the keyboard |
| The user closes it with Back | You can't be early. Fill the strip with the colour of the content's bottom edge until the new frame is there |

Read that colour while the keyboard is still open. Reading it when the keyboard starts to close came 40–120 ms too
late.

If the keyboard is wanted again while it is closing, resize at once. Don't wait for an animation that may not come.

## How to check

Record with `adb shell screenrecord` and count the black frames. Use `ffmpeg -vsync 0` when you extract them: by
default ffmpeg repeats frames to a fixed rate, and the count is wrong.

## Details

Black frames for each closing on the SM-X610, with Chrome for Linux:

| Window | Closed by | Before | After |
|---|---|---|---|
| Full screen, and half width | tapping outside the text field | 11–19 | 0 |
| Full screen | Back | 5–8 | 0 |
| Half width | Back | 3–5 | 0 and 1, in two runs |

The strip then shows the colour, not the content, until the content is drawn.

## Tested on

- xp on the SM-X610, 4 December 2026, for closing.
- The 250 ms without an animation were seen on the TB710FU in October 2026. For opening, no count of black frames was
  made.
- Not tried: a rotation, or Home, while the strip is filled.

**Also searched as:** IME · SurfaceView resize · black strip
