---
component: "Gboard with a physical keyboard, Android key dispatch"
status: observed
---

# Ctrl+Shift+V doesn't paste in an Android app while Gboard is the keyboard

Android · Gboard with a physical keyboard

- **Symptom:** the shortcut does nothing with a physical keyboard, although the app handles it. Other key combinations
  work.
- **Cause:** Android offers keys from a physical keyboard to the active keyboard app first. Gboard takes Ctrl+Shift+V,
  so the app never gets it.
- **Fix:** in the app: handle the shortcut in `dispatchKeyEventPreIme`, which runs before the keyboard app. Built; no
  test was recorded.
  - **Workarounds for users:** paste from the app's menu.

## What to do

1. Override `dispatchKeyEventPreIme` in the view that has the focus. If you can't change that class, override it in
   any parent view: the event passes through the parents first.
2. Check that your text view has the focus. Act on the shortcut and return `true`.
3. Take the release of the key as well as the press, and ignore repeats. A release that goes another way can leave
   [a key held down](backspace-stays-held-and-keeps-deleting.md).
4. Pass everything else to `super`, so that typing with a Chinese or Japanese keyboard app still works.

## How to check

Log the key events in `dispatchKeyEventPreIme` and in `onKeyDown`. With this fault, the V appears only in the first.

If it appears in neither, the keyboard may not send it. The
[HONOR Smart Touch Keyboard](../../devices/honor/honor-smart-touch-keyboard-drops-ctrl-shift-v.md) does that.

## Tested on

- Seen in xp's terminal on 19 October 2026. The device and Gboard's version weren't recorded.

**Also searched as:** `KEYCODE_V` · input method · physical keyboard shortcut
