---
devices: [TB336FU]
component: ZUI maximize transition, with an app that reports its redraw too early
status: workaround-tested
---

# A window flashes black around its old content while it is maximized on Lenovo's ZUI

▤ Lenovo TB336FU · Android 15 (ZUI 17)

- **Symptom:** for a moment after you maximize a window, its old small picture sits in the top left corner
  and the rest is black.
- **Cause:** ZUI covers the change with a snapshot, and removes it when the app says it has redrawn. The app
  said so when its window had the new size, but its content did not yet.
- **Fix:** in the app: hold back the redraw report until the content has the new size.

![Eight frames of a calculator being maximized. Reported at once, frame 3 is black with the old small picture in the top left corner. Reported when ready, the snapshot stays until the full-size picture is there.](assets/maximize.svg)

*Illustration. The black gap lasted 75–89 ms. The scene and the number of frames are invented.*

## What to do

This matters when something else draws the content, such as a remote desktop, a game engine or a separate
process.

1. Implement
   [`SurfaceHolder.Callback2.surfaceRedrawNeededAsync`](https://developer.android.com/reference/android/view/SurfaceHolder.Callback2#surfaceRedrawNeededAsync%28android.view.SurfaceHolder,%20java.lang.Runnable%29)
   and keep every `drawingFinished` it passes you. Android called it twice for each maximize, and holding
   only the first changed nothing.
2. Run them all when the first picture of the new size is ready.
3. Also run them if the change is cancelled, the surface goes away, or 300 ms pass, so a slow program can't
   block the transition.

## How to check

Record a [Perfetto](https://perfetto.dev/docs/) trace with SurfaceFlinger layers while maximizing. Look for
frames in which the snapshot is gone and the content layer still has its old size.

## Details

| GNOME Calculator, three maximizes each | Black frames | Start of the change to full-size content |
|---|---|---|
| Reported at once | 76, 75 and 89 ms | about 130 ms |
| Held for a fixed 200 ms | None | 301–339 ms |
| Held until the content has the new size | None | 178–189 ms |

Restoring the window to its smaller size never showed the gap.

## Tested on

- TB336FU, GNOME Calculator, and an X11 terminal with two maximizes, in xp.
- The TB522FU refuses this kind of maximize or opens a new window for it, and showed no gap.

**Also searched as:** black flash · requestFullscreenMode · SurfaceView
