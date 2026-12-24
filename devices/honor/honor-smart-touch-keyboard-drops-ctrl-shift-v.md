---
devices: [YLE-W09]
component: HONOR Smart Touch Keyboard
status: observed
---

# Ctrl+Shift+V doesn't paste with the HONOR Smart Touch Keyboard

▤ Honor YLE-W09 · Android 16 (MagicOS 10)

- **Symptom:** Ctrl+Shift+V, the usual paste shortcut in a terminal, does nothing.
- **Cause:** the keyboard sends Ctrl and Shift but no V while both are held. Why is unknown.
- **Fix:** none known. No app can fix this, because the key never arrives.
  - **Workarounds for users:** paste from the app's menu or with an on-screen key.

## How to check

Run `adb shell getevent -lt` and press the keys. Only `KEY_LEFTCTRL` and `KEY_LEFTSHIFT` appear. The same shortcut
sent by software does paste:

```sh
adb shell input keycombination KEYCODE_CTRL_LEFT KEYCODE_SHIFT_LEFT KEYCODE_V
```

It goes to the window that has focus.

If the V does appear in `getevent`, the keyboard isn't at fault.
[Gboard may have taken the shortcut](../../android/windows-and-input/gboard-takes-ctrl-shift-v-shortcut.md).

## Tested on

- One keyboard in one terminal app. No other keyboard was compared.

**Also searched as:** key rollover · ghosting · `KEY_V` · MagicPad 4
