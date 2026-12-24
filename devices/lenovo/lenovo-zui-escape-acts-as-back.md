---
devices: [TB522FU]
component: ZUI keyboard setting esc_to_back
status: observed
---

# The Esc key acts as Back on Lenovo's ZUI, so Vim stays in insert mode

▤ Lenovo TB522FU · Android 16 (ZUXOS 2.0.15)

- **Symptom:** Esc on a physical keyboard does nothing in a terminal or in Vim, or goes back.
- **Cause:** a ZUI setting turns the key into Android's Back before any app sees it.
- **Fix:** in the app: treat a Back with scan code 1 from a keyboard as Esc. This wasn't tried.
  - **Workarounds for users:** in Android's Settings, change what the keyboard's Esc key does.

## What to do

**In an app,** you can recognise the key: it arrives as `KEYCODE_BACK` with scan code 1, from the keyboard's
device. A real Back gesture has no such scan code.

**Workarounds for users:** the menu's exact name in Settings was not recorded; look among the keyboard settings. Until then,
an on-screen Esc key in the terminal still works.

## How to check

- `adb shell settings get system esc_to_back` prints `1` while the change is active.
- `adb shell getevent -lt` shows `KEY_ESC` when you press the key, although the app receives Back.

## Tested on

- A Logitech MX Keys over Bluetooth. The setting and both events were read on the tablet; the key was not
  tested again after changing the setting.

**Also searched as:** `KEYCODE_ESCAPE`
