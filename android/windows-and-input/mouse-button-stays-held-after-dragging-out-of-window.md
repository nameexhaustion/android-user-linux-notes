---
component: "Android mouse events, ACTION_BUTTON_RELEASE"
status: observed
---

# A mouse button stays pressed after you drag out of the window and let go

Android · apps that pass a mouse on to another program

- **Symptom:** in a remote desktop, virtual machine or Linux app, you drag beyond the edge of the window and let go.
  The program still behaves as if the button were down: it goes on selecting or dragging.
- **Cause:** Android sends `ACTION_BUTTON_RELEASE` to whatever is under the pointer, as it does with hovering.
  Outside the view it never reaches you. The gesture's `ACTION_UP` still does.
- **Fix:** in the app: on `ACTION_UP` and `ACTION_CANCEL`, release every button that you still hold. Built; no test
  was recorded.

## What to do

1. Keep a set of the buttons that you have passed on as pressed.
2. On `ACTION_BUTTON_RELEASE`, release the button only if it is in the set.
3. On `ACTION_UP` or `ACTION_CANCEL`, send the last position, then release what is left in the set.

One exception: if your app has just asked to capture the pointer, a cancel doesn't mean that the button was let go.
See [a drag lets go by itself](drag-stops-when-app-captures-pointer.md).

For the opposite fault, where a press never arrives, see
[clicks do nothing](clicks-do-nothing-without-button-press-event.md).

## How to check

Log `getActionMasked()` and `getButtonState()`, press inside the window, and let go outside. `ACTION_UP` arrives
without an `ACTION_BUTTON_RELEASE`.

## Tested on

- Met in xp on 16 October 2026. The device wasn't recorded.

**Also searched as:** stuck mouse button · drag outside window
