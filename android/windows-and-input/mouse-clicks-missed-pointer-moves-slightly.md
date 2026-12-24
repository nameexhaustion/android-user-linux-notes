---
component: "Android views that tell a click from a drag by the touch slop"
status: reproduced
---

# Touchpad clicks on an Android view are dropped now and then

Android · custom views used with a touchpad or mouse

- **Symptom:** some clicks on a button or handle do nothing. Fingers always work. It is worst with the kind of
  touchpad that you press down.
- **Cause:** pressing the touchpad nudges the pointer. The view counts a press as a click only if the pointer moved
  less than one touch slop, and on a monitor that can be as little as 8 pixels.
- **Fix:** in the view: allow a mouse or touchpad several touch slops. Keep one for fingers.

## What to do

This concerns your own touch handling. Android's `Button` doesn't work this way.

1. On `ACTION_DOWN`, note whether the event comes from a mouse: `isFromSource(InputDevice.SOURCE_MOUSE)`.
2. On `ACTION_UP`, accept the click if the pointer moved less than
   `4 * ViewConfiguration.get(context).getScaledTouchSlop()`. For a finger, use one slop.
3. If the view also reacts to a swipe, let the mouse start that only beyond the same four slops.

If clicks fail only near the right edge of a list that scrolls, the cause is
[the scroll bar](mouse-clicks-ignored-at-right-edge-of-list.md).

## How to check

Send a click that drifts, on the screen where it fails:

```sh
adb shell input mouse motionevent DOWN 500 500
adb shell input mouse motionevent MOVE 510 500
adb shell input mouse motionevent UP 510 500
```

For a second screen, put `-d <display id>` after `mouse`.

## Tested on

- xp on a monitor connected to a tablet, on 16 October 2026. The model wasn't recorded. A user met the fault with the
  tablet's keyboard touchpad.
- With injected clicks, a drift of 10 pixels sideways was dropped before the change. After it, drifts of 2, 10 and
  20 pixels all counted as clicks, and a finger's swipe was still a swipe.

**Also searched as:** missed clicks · `ACTION_MOVE` · trackpad click
