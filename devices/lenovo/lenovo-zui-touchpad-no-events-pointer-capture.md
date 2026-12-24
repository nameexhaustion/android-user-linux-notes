---
devices: [TB710FU]
component: ZUI's touchpad handling under pointer capture
status: workaround-tested
---

# Lenovo keyboard touchpad stops working in games that capture the pointer

▤ Lenovo TB710FU · Android 16 (ZUI), with Lenovo's keyboard

- **Symptom:** in a game with mouse look, such as Minecraft, moving a finger on the touchpad does nothing.
- **Cause:** ZUI runs the touchpad in an older Android mode that presents it only as a mouse. That mode
  switches itself off when an app captures the pointer, so the app gets no events at all.
- **Fix:** in the app: don't capture the pointer for such a touchpad; hide the cursor and follow its
  movement instead.
  - **Workarounds for users:** use a mouse.

## What to do

1. **Find the touchpad.** Its `InputDevice` has `SOURCE_MOUSE` but not `SOURCE_TOUCHPAD`, and it reports
   touch sizes (`AXIS_TOUCH_MAJOR`).
   Lenovo's own keyboard may report no touch sizes. Then take a device without a wheel (`AXIS_VSCROLL`), or one
   that has sent an event with `TOOL_TYPE_FINGER`. Check again when a device changes.
2. **While the game wants the pointer,** don't call `requestPointerCapture()`. Hide the cursor with
   `PointerIcon.TYPE_NULL`.
3. **Take the movement** from `AXIS_RELATIVE_X` and `AXIS_RELATIVE_Y` where they are present, else from the
   change in position. In a test with a simulated touchpad, movement continued past the edge of the screen.

In a floating window the hidden cursor can still leave the window.

## How to check

Log the events of a view that has captured the pointer. A mouse gives `SOURCE_MOUSE_RELATIVE` events. On
this touchpad nothing arrives.

## Tested on

- Minecraft in xp, played with the real touchpad after the change. A simulated mouse worked under capture.
- An OPPO PKM110 with Android 16 reports a touchpad with both sources and does send events under capture,
  so this isn't Android 16 itself.

**Also searched as:** pointer lock
