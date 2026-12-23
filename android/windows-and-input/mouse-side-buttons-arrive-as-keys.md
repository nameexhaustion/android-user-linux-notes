---
devices: [YLE-W09, TB522FU]
component: Android mouse input
status: observed
---

# A mouse's Back and Forward buttons do nothing because Android sends them as keys

▤ Honor YLE-W09 · Android 17 (MagicOS 11)<br>
▤ Lenovo TB522FU · Android 17 (ZUXOS 2.5)

- **Symptom:** left click works in an app, but the side buttons that should go back and forward do
  nothing.
- **Cause:** Android sends each side button as a key press, `KEYCODE_BACK` or `KEYCODE_FORWARD`, with the
  mouse as its source. An app that waits for a mouse button event never sees one.
- **Fix:** in the app: handle those two keys when they come from a mouse, as well as mouse button events. No
  test with the real buttons was recorded.

## What to do

- Accept `KEYCODE_BACK` (4) and `KEYCODE_FORWARD` (125) from `SOURCE_MOUSE`, and turn a press and its
  release into one click of that button.
- Keep handling `ACTION_BUTTON_PRESS` and `ACTION_BUTTON_RELEASE`. If both forms arrive for one press,
  count it once.
- Drop a click that is still waiting for its release when the pointer moves to another window.

Reading the mouse from `adb shell` also works, but stops whenever adb disconnects.

## How to check

`adb shell getevent -lt` should show `BTN_SIDE` and `BTN_EXTRA`. Then log what the focused view gets in
`dispatchKeyEventPreIme`. In these traces the keys had scan code 0.

## Tested on

- A Logitech MX Master 3S over Bluetooth on both tablets. The keys arrived in the same form on each.
- The handling above passed automated tests. Pressing the real buttons with it was not recorded.

## References

- AOSP: [CursorInputMapper.cpp](https://android.googlesource.com/platform/frameworks/native/+/refs/heads/android16-release/services/inputflinger/reader/mapper/CursorInputMapper.cpp) makes the key events
  (`synthesizeButtonKeys`).
