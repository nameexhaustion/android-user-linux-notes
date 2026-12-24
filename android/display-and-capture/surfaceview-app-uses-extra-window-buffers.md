---
devices: [TB336FU, YLE-W09]
component: Android's own window buffers behind a SurfaceView
status: workaround-tested
---

# A SurfaceView app uses 30–90 MB of graphics memory for each window that nobody sees

▤ Lenovo TB336FU · Android 15 (ZUI 17) · Mali-G57<br>
▤ Honor YLE-W09 · Android 16 (MagicOS 10) · Adreno 829

- **Symptom:** a game, video or remote desktop fills its window with a `SurfaceView`. `dumpsys SurfaceFlinger` still
  lists two to four buffers of the full window size named `VRI[YourActivity]`.
- **Cause:** Android draws the rest of the window, which is mostly a transparent hole, into buffers of its own. It
  keeps as many as the busiest moment needed.
- **Fix:** in the app: take the window's surface with `Window.takeSurface()`. Android then draws nothing into it, and
  you draw the few remaining views yourself.

## What to do

1. In `onCreate`, call `getWindow().takeSurface(callback)`. Views are still laid out and still get touches, keys and
   insets, but nothing they draw is shown.
2. Put a plain colour layer under the `SurfaceView` for the background. Use a layer order below −2, where a
   `SurfaceView` sits by default. At −2 too, it covered the content after a return from Recents.
3. Give each view that must stay visible a small `SurfaceControl` of its own, and draw into it with
   `Surface.lockCanvas`. Draw again when the view is invalidated or laid out.
4. **Keep touches working.** A window that is full screen or in split screen gets no touches without a buffer. Post
   one fully transparent buffer of the window's size, and again after each resize.
5. Make the window's background transparent as well as its pixel format. Android resets the format from the theme's
   background, and an opaque buffer then hides everything.

| Window | Needs the transparent buffer? |
|---|---|
| Full screen, split screen | Yes |
| Floating, never full screen before | No. Android limits its touches to its task |
| Floating, was full screen before | Yes. The old buffer stays and cuts the content off at its size |
| Floating on [Samsung's One UI 9](../../devices/samsung/samsung-one-ui-floating-window-gets-no-taps.md) | Yes |

On Android 13, a native layer made with `ASurfaceControl_createFromWindow` [can
fail](../../devices/oppo/oppo-android-13-black-status-bar-native-layer.md). Make it in Java there.

## How to check

`adb shell dumpsys SurfaceFlinger` lists the allocated buffers with their sizes. Look for `VRI[` and your activity's
name.

## Details

| Window | Android's buffers | After |
|---|---|---|
| TB336FU, full screen | 32–36 MB | 16 MB |
| TB336FU, split half | not recorded | 7.9 MB |
| TB336FU, floating | 8–12 MB | 0 |
| YLE-W09, nearly full screen | 3 × 28 MB | not measured |

**What doesn't help:**

| Idea | Why not |
|---|---|
| Fewer buffers | No Java call lowers the count |
| 16-bit colour | Halves the size, but gradients and rounded corners show bands |
| A software-drawn window | Still full-size buffers, usually two or more |
| A small buffer scaled up to the window | The scale also applies to the `SurfaceView`'s layer |

**The cost:** resizing by dragging can show your own layers one frame late.

## Tested on

- xp on the TB336FU, 4 November 2026: floating, full screen, split screen, Recents and the soft keyboard.
- On the YLE-W09 only a floating window that had been full screen was checked.

**Also searched as:** ViewRootImpl buffers · BufferQueue memory · SurfaceView graphics memory
