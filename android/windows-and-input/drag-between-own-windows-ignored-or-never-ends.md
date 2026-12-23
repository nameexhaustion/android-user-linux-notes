---
devices: [TB710FU, SM-S731B]
component: Android drag and drop with several windows of one app
status: workaround-tested
---

# A drag from one window of an app to another is ignored, or never ends (getLocalState() is null)

▤ Lenovo TB710FU · Android 16 (ZUXOS 1.5) · Snapdragon 8 Gen 3 · Adreno 750<br>
📱 Samsung SM-S731B · One UI, DeX

- **Symptom:** an app has two windows. The second one ignores what you drag from the first. Or the first window closes
  during the drag, and the app goes on as if the drag still ran and takes no more input.
- **Cause:** `DragEvent.getLocalState()` returns the object only in the activity where the drag began. When that
  activity's view is gone, it gets no `ACTION_DRAG_ENDED` either, but the other windows still do.
- **Fix:** in the app: keep the state of the drag in one place for the whole app, and end it on the event from any of
  its windows.

## What to do

1. **Recognise your own drag** by an ID that you keep outside the windows, and by the MIME type of the `ClipData`. Don't
   rely on `getLocalState()`.
2. **When the source view is detached,** drop only your reference to the view. Keep the ID, or the drop and the end in
   the other windows are ignored.
3. **If the app has no window left on that display,** end the drag yourself. No event will come.
4. **Take a new press as the end.** If a finger or button goes down on that display while you still think a drag is
   running, its end was lost.
5. **Call `cancelDragAndDrop()` in the source window.** In another window it does nothing except write `No active drag to
   cancel` to the log.

## How to check

Log every `DragEvent` with its action and window. Drag from window A to window B, once normally and once with A closing as
the drag starts.

## Details

**Documented by Android:** where `getLocalState()` works, and that `cancelDragAndDrop()` belongs to the window of the
drag's start.

**Seen:** the other window's missing local state on the TB710FU. On the SM-S731B, Chrome for Linux hid its window as a tab
was dragged out of it, and the drag went on over the other window. The app froze there because it had cleared its own
drag ID at that moment, the mistake in step 2.

## Tested on

- ▤ Lenovo TB710FU, 2 October 2026: with step 1, a Chrome tab could be dropped on another window, also when its own
  window closed.
- 📱 Samsung SM-S731B, 10 December 2026: steps 2 to 4 were built after the freeze. A tab drag with them isn't on record.

## References

- [`DragEvent.getLocalState()`](https://developer.android.com/reference/android/view/DragEvent#getLocalState())
- [`View.cancelDragAndDrop()`](https://developer.android.com/reference/android/view/View#cancelDragAndDrop())
