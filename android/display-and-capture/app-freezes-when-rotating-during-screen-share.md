---
devices: [CPH2343]
component: an app's window buffers (BLASTBufferQueue, SurfaceFlinger)
status: reproduced
---

# An app that shares the screen stops responding (ANR) when the phone is rotated

📱 OPPO CPH2343 · Android 13 (ColorOS 13)

- **Symptom:** after about five rotations during a screen share, the app that captures the screen stops responding. The share
  keeps its old shape, so it stays landscape on a phone held upright.
- **Cause:** unknown. The app's main thread waits for its render thread, which waits for a free buffer for the app's own
  window. SurfaceFlinger, which draws the screen, doesn't give one back.
- **Fix:** none known for the freeze. In the app: run the share on a thread of its own, so that it keeps going and follows the
  rotation.
  - **Workarounds for users:** keep the phone in one position while you share. This wasn't tested.

## What to do

Nothing that is posted to the main thread runs during the freeze. In xp that included the resize of the share. The rotation
was reported, but nothing acted on it.

Create a `HandlerThread` for the share and use its `Handler` for:

- the listener from `DisplayManager.registerDisplayListener`;
- the callback from `MediaProjection.registerCallback`;
- `VirtualDisplay.resize`, `setSurface` and `release`, and any delay before them.

Keep calls that belong to the app's service or windows on the main thread.

## How to check

Read the main thread and `RenderThread` in the ANR trace. Without root, the traces are in the zip that `adb bugreport` makes,
under `FS/data/anr/`. This fault shows:

- main thread: `HardwareRenderer.setStopped`, called from `ViewRootImpl.performDraw`;
- `RenderThread`: `eglSwapBuffers`, then `BLASTBufferQueue::flushAndWaitForFreeBuffer`.

If the share has the wrong shape but the app still responds, look for
[a screen size read through the wrong context](screen-size-and-rotation-follow-focused-screen.md) instead.

## Details

An outdated screen size was the first suspicion, and it was wrong. Every way of asking for the size agreed, and was already
new 160 ms after the rotation was reported.

It doesn't happen every time: before the change, one run followed all 12 rotations. On 1 December the same phone had a similar
hang just after an app was installed, with no screen share mentioned. It lasted over 4.5 minutes and wasn't seen
again. Whether the two are related is unknown.

## Tested on

- 📱 CPH2343, 30 November 2026, rotated with adb. The freeze was found in the ANR traces of several runs.
- With the share on its own thread, it followed 12 of 12 rotations in each of two runs. The app still stopped responding
  during the first of them.
- Not tested: rotating without a share, and rotating other devices.

**Also searched as:** application not responding · isn't responding · nSetStopped · wrong aspect ratio
