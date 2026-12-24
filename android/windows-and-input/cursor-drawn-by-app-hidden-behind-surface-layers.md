---
devices: [YLE-W09]
component: Android view overlays above SurfaceControl layers
status: reproduced
---

# A pointer or overlay drawn by an app is invisible over its video or remote screen

▤ Honor YLE-W09 · Android 17 (MagicOS 11)

- **Symptom:** an app draws its own mouse pointer. It shows on the app's ordinary screens and disappears over the content of
  a remote desktop, an emulator or a video. Clicks still land in the right place.
- **Cause:** the pointer is in a view overlay, which is drawn into the window's own surface. The content has layers of its
  own (`SurfaceControl`) above that surface, and they cover it.
- **Fix:** in the app: give the pointer a layer of its own, above the content's layers.

![A finger moves on a floating trackpad, twice. Over a window drawn in a layer of its own, no pointer is visible, and a dashed ring marks where it should be. Over a settings page, the pointer is there.](assets/app-pointer-hidden-by-layer.svg)

*Illustration with invented windows. The dashed ring only marks where the pointer should be.*

## What to do

1. Create a small `SurfaceControl` for the pointer as a child of the window's root layer, with a higher layer number than
   the content.
2. Draw the picture once. To move the pointer, change only the layer's position.
3. Draw again only when the pointer's shape changes.
4. Release the layer when the pointer is hidden for good.

Don't draw the pointer into the content's buffers: you would have to repair the old spot at every move, also while the
content stands still.

## How to check

Take a screenshot with the pointer over the content, and one with it over an ordinary view. With this fault only the second
shows it.

## Tested on

- ▤ Honor YLE-W09, 29 November 2026, with a test app: no pixel of the pointer showed over the layers before the change.
  After it, the arrow and a custom shape both showed. Moving it took 0.06 ms, and the first drawing 0.94 ms.

## References

- [SurfaceControl.Transaction](https://developer.android.com/reference/android/view/SurfaceControl.Transaction):
  `setLayer` and `setPosition`

**Also searched as:** ViewOverlay · custom cursor
