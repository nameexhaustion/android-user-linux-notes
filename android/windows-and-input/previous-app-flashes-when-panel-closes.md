---
devices: [YLE-W09]
component: apps with a full-screen panel over other windows
status: workaround-tested
---

# The previous app flashes when a full-screen panel closes onto another window

▤ Honor YLE-W09 · Android 16 (MagicOS 10)

- **Symptom:** you pick a window in a full-screen panel, such as an app's own window switcher. The app that
  was in front before flashes up, and then the window you picked appears.
- **Cause:** the panel closes as soon as you tap. Android needs a moment to bring the other window forward,
  and until then the old one is visible.
- **Fix:** in the app: keep the panel up until the chosen window has the focus and has drawn.

![Eight numbered frames. The map is chosen in a panel while mail is the app behind. When the panel closes at once, mail shows in frames 2 and 3. When the panel waits, the map follows it directly.](assets/panel-close-flashes-previous-app.svg)

*Illustration. The order is as recorded. The apps and the number of frames are invented.*

## What to do

1. Ask Android to bring the chosen window forward, and leave the panel where it is.
2. Wait until that window has the focus **and** has drawn a frame. Focus alone can come too early.
3. Then close or fade the panel. Close it after 500 ms in any case, so that a window that never gets ready
   can't block it.
4. Ignore further taps in the panel while it waits.

If the chosen window draws through its own surface (`SurfaceView`, `takeSurface`, a native renderer), take the
"has drawn" signal from that renderer.
[`registerFrameCommitCallback`](https://developer.android.com/reference/android/view/ViewTreeObserver#registerFrameCommitCallback%28java.lang.Runnable%29)
only reports frames from Android's hardware renderer for views. Without one, every switch lasts the full
500 ms.

## How to check

Record the screen while you switch between two windows of clearly different colours, and step through the
frames after the tap.

## Details

The old app showed for 130 ms in the recording. With the wait, a second recording showed the chosen window
coming over the panel with nothing in between.

## Tested on

- One recording before the change and one after it, of the window switcher in xp.
- The order of events in the app causes this, so other devices should show it too. Only this one was recorded.
- The advice on windows with their own surface comes from reading the code. It was not checked on a device.

**Also searched as:** flicker · flash · overlay · onWindowFocusChanged · moveTaskToFront
