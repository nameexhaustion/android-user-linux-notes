---
devices: [TB336FU, TB522FU, TB710FU]
component: "Android mouse events without ACTION_BUTTON_PRESS"
status: observed
---

# Clicks from a virtual mouse or a touchpad tap do nothing in one app

▤ Lenovo TB336FU · Android 15 (ZUI 17)<br>
▤ Lenovo TB522FU · Android 16 (ZUXOS 2.0)<br>
▤ Lenovo TB710FU · Android 16 (ZUXOS 1.5)

- **Symptom:** a remote-control tool moves the pointer, but its clicks do nothing. Or tapping a keyboard cover's
  touchpad does nothing, and tap and drag doesn't select text. A real mouse works.
- **Cause:** the app waits for `ACTION_BUTTON_PRESS`. Android sends that for a real mouse, but not for these two.
- **Fix:** in the app: also take a click from the plain touch events, as in the table. Built, not tested on a device.
  - **Workarounds for users:** use a real mouse in that app.

## What to do

| Source of the click | What arrives | What to do |
|---|---|---|
| Virtual pointing device made as a drawing tablet with a mouse tool (uinput). A drawing tablet's puck should look the same | `ACTION_DOWN`, `ACTION_MOVE` and `ACTION_UP` with the button only in `getButtonState()` | On each event, compare the button state with the buttons you hold, and press or release the difference |
| Tap on the touchpad of a Lenovo keyboard cover | `SOURCE_MOUSE`, `TOOL_TYPE_FINGER`, no classification and a button state of 0 | Treat the finger as the left button: a tap is a click, a touch that moves is a drag |

**Count a click once.** A real mouse sends `ACTION_BUTTON_PRESS` as well as the touch events. Ignore it for a button
that you already hold.

**For the touchpad:** if a second finger joins, undo the press. A swipe with two fingers looks similar, so
[check the classification](two-finger-swipe-selects-text.md) first.

If clicks arrive but in the wrong place, see
[remote control clicks land on the monitor](remote-mouse-clicks-go-to-monitor.md).

## How to check

Log the action, source, tool type, button state and classification of each event, and compare a click from a real
mouse with one that fails.

## Tested on

- **Virtual mouse:** Chrome for Linux in xp on the TB336FU, on 29 October 2026. No log of the events was kept.
- **Touchpad:** a terminal on the TB522FU, on 25 November 2026. The form of the events was taken from the
  TB710FU's cover and from the code, not logged on the TB522FU.

**Also searched as:** TouchInputMapper · tap to click · drawing tablet puck
