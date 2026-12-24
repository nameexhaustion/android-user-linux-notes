---
devices: [TB710FU, TB522FU]
component: Android touchpad gestures (Android 14 and later)
status: workaround-tested
---

# A two-finger touchpad swipe selects text instead of scrolling

▤ Lenovo TB710FU · Android 16 (ZUXOS 1.5)<br>
▤ Lenovo TB522FU · Android 16 (ZUXOS 2.0)

- **Symptom:** swiping with two fingers on a keyboard cover's touchpad drags a selection through the text.
- **Cause:** Android 14 and later send the swipe as one made-up finger that touches at the pointer and
  moves. An app that treats a touch at the pointer as a left click sees a drag.
- **Fix:** in the app: read the event's classification and scroll when it is
  `CLASSIFICATION_TWO_FINGER_SWIPE`.

![The same upward two-finger swipe selects three lines of text, or scrolls the terminal by three lines.](assets/trackpad-scroll.svg)

*Illustration. The text and the distance are invented.*

## What to do

Touches from the touchpad have a mouse source, `TOOL_TYPE_FINGER` and no pressed button. Tell them apart
like this:

| What arrives | Meaning | Action |
|---|---|---|
| [`CLASSIFICATION_TWO_FINGER_SWIPE`](https://developer.android.com/reference/android/view/MotionEvent#CLASSIFICATION_TWO_FINGER_SWIPE) | Two-finger swipe | Scroll by the finger's movement; end the scroll when it lifts |
| `CLASSIFICATION_PINCH`, or a second finger joining an unclassified one | Pinch | Zoom |
| One unclassified finger that lifts without moving | Tap to click | Left click at the pointer |
| One unclassified finger that touches at the pointer and then moves | Tap and drag | Press the left button and drag |

Three details can break this on the TB710FU:

- The final `ACTION_UP` can come from a touchscreen source without a classification. Remember which
  gesture is running and don't check again at the end.
- The scroll distance axes (`AXIS_GESTURE_SCROLL_X_DISTANCE` and `_Y_DISTANCE`) read 0, so use the
  finger's position.
- For a pinch, the two fingers arrive with different sources. A parent view that splits touches passes
  on only the first; turn off motion event splitting there.

If a tap does nothing at all, see [clicks do nothing](clicks-do-nothing-without-button-press-event.md).

A real mouse needs a similar check on the TB710FU, because its button down and up also come from a touchscreen
source. See [the menu that closes when clicked](menu-closes-on-mouse-click-hover-exit.md).

## How to check

Log the source, tool type, button state and classification of each `MotionEvent` during a swipe. A
click-drag with the touchpad's button held down must still select text.

**Without a touchpad,** make a simulated one with `adb shell uinput -`, which reads the device and its events as
JSON. It needs the properties `INPUT_PROP_POINTER` and `INPUT_PROP_BUTTONPAD`, the multi-touch axes for slot,
position and tracking ID, and the keys `BTN_TOUCH`, `BTN_TOOL_FINGER` and `BTN_TOOL_DOUBLETAP`. Two fingers then
arrive as `TWO_FINGER_SWIPE`. This was used on the TB710FU.

## Tested on

- TB710FU keyboard cover: two-finger scrolling, tap to click, pinch, two-finger tap and press-and-drag
  worked in Chrome for Linux. Tap and drag was checked with a simulated touchpad and xfce4-terminal.
- TB522FU keyboard cover: only the tap and the tap and drag were examined. They also arrive without a
  button.

## References

- AOSP: [GestureConverter.cpp](https://android.googlesource.com/platform/frameworks/native/+/refs/heads/android16-release/services/inputflinger/reader/mapper/gestures/GestureConverter.cpp)

**Also searched as:** `AXIS_GESTURE_SCROLL_Y_DISTANCE`
