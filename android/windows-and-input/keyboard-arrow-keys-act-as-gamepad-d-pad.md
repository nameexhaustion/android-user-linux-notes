---
devices: [TB522FU]
component: Apps that forward both keyboards and game controllers
status: observed
---

# A physical keyboard's arrow keys arrive as a game controller's D-pad

▤ Lenovo TB522FU · Lenovo's keyboard

- **Symptom:** the arrow keys do nothing in a program, or they move a game character, while all other keys work.
- **Cause:** Android uses the same key codes, `KEYCODE_DPAD_UP` and so on, for arrow keys and D-pads. A keyboard can
  also present itself as a game controller. An app that picks out controller keys first then takes the arrows too.
- **Fix:** in the app: look at the scan code, and check whether the device has letter keys. Tested only with simulated
  devices.

## What to do

1. When a device connects, call `InputDevice.hasKeys(KEYCODE_Q, KEYCODE_A, KEYCODE_Z)`. If it has all three, it is a
   keyboard, whatever its sources say. Store the answer for as long as the device is connected, so that a press and
   its release are treated alike.
2. On such a device, treat these scan codes as arrow keys: 103 (up), 105 (left), 106 (right), 108 (down).
3. Send everything else with a D-pad code or a gamepad button to the controller, as before. A controller without
   letter keys keeps its arrows.

`SOURCE_DPAD` and `SOURCE_GAMEPAD` don't settle it. The key code doesn't either.

## How to check

Log `getScanCode()`, `getKeyCode()` and `getSource()` for an arrow key. In a Linux program that receives a virtual
controller, watch that controller's `ABS_HAT0X` and `ABS_HAT0Y` while you press the arrows. They must stay at 0.

## Tested on

- TB522FU, 30 November 2026, in xp: all four arrows moved the virtual controller's two axes. The keyboard's own
  sources and scan codes weren't recorded.
- The fix passed with simulated input devices, with and without the gamepad source. It wasn't run on the tablet.
