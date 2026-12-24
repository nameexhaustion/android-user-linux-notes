---
devices: [TB522FU]
component: SurfaceView apps, the time before their first frame
status: observed
---

# A SurfaceView app flashes black when it opens or returns to the front

▤ Lenovo TB522FU · Android 17 (ZUXOS 2.5.10)

- **Symptom:** you open an app that draws through a `SurfaceView`, or switch back to it. Its last picture shows
  for a moment, then the window goes black, then the real content appears.
- **Cause:** Android covers a returning app with a snapshot of its last picture, but only until the app's own
  window has drawn once. Here that first drawing was a black background, and the content came later.
- **Fix:** in the app: draw a plain cover over the `SurfaceView` until its first frame is there. Not yet
  confirmed by eye.

![Four numbered frames of returning to a notes app: the home screen, Android's snapshot of the app, a completely black window, and the app's first new picture.](assets/surfaceview-black-first-frames.svg)

*Illustration with an invented app. How long the black lasted was not recorded.*

## What to do

These steps are for apps whose `SurfaceView` is filled from elsewhere: a game engine, a video, a remote screen.

1. Put a view above the `SurfaceView` with the content's usual background colour, and an icon if you like.
   Remember the colour from the last time.
2. Remove it when the first real frame has been drawn, not when the surface is created. Set a limit, such as
   2 seconds, in case no frame comes.
3. Give the window and its splash screen a background in that colour too. A dark theme's black background shows
   before any of your code runs.

Don't hold back the window's first drawing to keep Android's snapshot up longer. That risks running into
Android's time limits for a new surface and for the transition. This is a judgement from reading the code; it
was not tried.

## How to check

Record the screen while you switch back to the app and step through the frames. To confirm the cause, give the
window a bright background colour for one test. If the flash takes that colour, you are looking at your own
window and not at the `SurfaceView`.

## Details

| Case | What was found |
|---|---|
| Return to a full-screen app | The snapshot went about 60 ms after `onRestart`, once the black background had drawn |
| App in a hidden split, opened full screen instead | A black splash screen, then a black window. About 200 ms of it was spent waiting for the old window |
| Window opened into the other half of a split | Its title bar stayed black for about 3 s. That came from how this app picks the bar's colour, a separate fault |

## Tested on

- xp, which shows Linux programs in `SurfaceView`s, with Lenovo's split screen in use.
- The flash was seen on the tablet. The cause comes from reading the app's code and one system log per case.
- That other `SurfaceView` apps and other makers' devices behave the same is an inference. The snapshot belongs
  to Android, not to Lenovo's ZUI, but only this tablet and app were looked at.

**Also searched as:** starting window · SnapshotStartingWindow · task snapshot · windowBackground · black screen
