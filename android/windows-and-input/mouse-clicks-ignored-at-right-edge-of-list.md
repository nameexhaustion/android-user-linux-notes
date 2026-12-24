---
component: "Android ScrollView, mouse dragging of the scroll bar"
status: observed
---

# Mouse clicks at the right edge of a list do nothing once the list scrolls

Android · ScrollView with a mouse or touchpad

- **Symptom:** buttons at the right end of a list's rows ignore the mouse. A finger works. With fewer rows, when the
  list doesn't need to scroll, the mouse works too.
- **Cause:** a list that scrolls has a scroll bar that a mouse can drag. Android widens the area that catches the
  mouse to 48 dp at the edge, so a press on your button goes to the scroll bar.
- **Fix:** in the app: keep buttons at least 48 dp away from that edge, or stop the list from intercepting mouse
  presses beside the visible scroll bar. The second was built, not tested on a device.

## What to do

**Simplest:** give the rows padding on the side of the scroll bar.

**If the buttons must stay at the edge,** make a subclass of the `ScrollView` and override `onInterceptTouchEvent`:

1. Act only on `ACTION_DOWN` from `InputDevice.SOURCE_MOUSE`.
2. If the press is left of the visible bar, that is, `x < getWidth() - getVerticalScrollbarWidth()` minus a few dp,
   return `false` without calling `super`.
3. Pass everything else to `super`, so that the bar itself can still be dragged.

The mouse wheel keeps scrolling the list.

If clicks fail anywhere in the view, and only sometimes, see
[touchpad clicks are dropped now and then](mouse-clicks-missed-pointer-moves-slightly.md).

## How to check

Remove rows until the list no longer scrolls. If the mouse then works in the same place, this is the cause.

## Tested on

- Seen in xp on 16 October 2026. The device wasn't recorded.
- The cause was read in Android's source: `ViewGroup.onInterceptTouchEvent` calls `isOnScrollbarThumb`.

**Also searched as:** scrollbar thumb · 48dp · scrollbarStyle
