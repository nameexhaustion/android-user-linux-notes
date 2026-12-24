---
devices: [CPH2343]
component: Apps that forward Android key events by scan code
status: observed
---

# Gboard types 7 instead of & in a remote-control or terminal app, and capitals turn lowercase

📱 OPPO CPH2343 · Android 13 (ColorOS 13)

- **Symptom:** typing `&` on Gboard's screen keyboard enters `7`. Capital letters arrive in lower case.
- **Cause:** in a field without a text type (`TYPE_NULL`), Gboard sends key events with the scan codes of
  a real keyboard: the 7 key for `&`, with Shift as a separate tap. An app that takes any scan code for a
  real keyboard then forwards the key without its Shift.
- **Fix:** in the app: treat an event as coming from the screen keyboard if its scan code is 0 **or** it
  carries `FLAG_SOFT_KEYBOARD`, and send its character instead of its key. Not tried on a device.

## What to do

```java
boolean soft = event.getScanCode() == 0
        || (event.getFlags() & KeyEvent.FLAG_SOFT_KEYBOARD) != 0;
```

For such an event use `getUnicodeChar()`, which already takes Shift into account. The receiving side
should type that character in its own keyboard layout. Keep forwarding scan codes for real keyboards.

## How to check

Log `getScanCode()`, `getFlags()` and `getMetaState()` for `&` and for a capital letter. This is the
fault if the scan code belongs to 7 and the soft-keyboard flag is set.

## Tested on

- xp's remote screen, controlling the CPH2343. The events were recorded there. The corrected version was
  compiled and its automatic tests passed, but it wasn't tried on a device.

**Also searched as:** `KEY_7` · ampersand
