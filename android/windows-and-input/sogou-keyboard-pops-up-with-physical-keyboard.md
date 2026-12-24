---
devices: [PKM110]
component: Sogou keyboard (com.sohu.inputmethod.sogouoem)
status: observed
---

# The Sogou keyboard bobs up and down while you type on a physical keyboard

📱 OPPO PKM110 · Android 16 · Sogou, the phone's default keyboard

- **Symptom:** you type on a physical keyboard, and the on-screen keyboard keeps rising over the app. In an app
  that puts it away again, it bobs up and down.
- **Cause:** the keyboard app shows itself whenever the text or the cursor changes. It does so even with
  Android's option to show the on-screen keyboard beside a physical one turned off.
- **Fix:** none known in the keyboard app. In an app that takes keys itself: keep the keyboard away from the
  window with `FLAG_ALT_FOCUSABLE_IM` (not tried on the phone).
  - **Workarounds for users:** try another keyboard app, which may not do this (not tested).

![Four numbered frames of typing on a physical keyboard. The on-screen keyboard covers the lower half in frames 2 and 4 and is gone in frames 1 and 3.](assets/sogou-keyboard-bobs.svg)

*Illustration. The app here hid the keyboard 250 ms after it appeared. The text and the time between frames are
invented.*

## What to do

For developers of a terminal, a remote desktop or another app that takes keys itself:

1. While you don't want the on-screen keyboard, set `FLAG_ALT_FOCUSABLE_IM` on the window. Android then
   doesn't connect the keyboard app to it, and keys come straight to you.
2. When the user asks for the keyboard, clear the flag, wait for the window's next layout, then show the
   keyboard.

Hiding the keyboard each time it appears is what makes it bob. The flag has a cost: the keyboard app can no
longer turn physical keys into Chinese, Japanese or Korean text.

## How to check

- `adb shell settings get secure show_ime_with_hard_keyboard` prints `0` when the option is off.
- `adb shell dumpsys input_method` keeps a history of show and hide requests. Requests that the keyboard app
  made itself have the reason `SHOW_SOFT_INPUT_FROM_IME`. The history goes back further than logcat.

## Tested on

- xp's terminal, with a simulated physical keyboard from a remote-control tool. Android reported a QWERTY
  keyboard as present. A keyboard connected by cable or Bluetooth was not tried.
- The flag was built into the app but not tried on the phone.

**Also searched as:** requestShowSelf · IME · soft keyboard · hardware keyboard · 搜狗输入法
