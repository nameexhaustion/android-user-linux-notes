---
devices: [SM-S731B]
component: Samsung Keyboard and CursorAnchorInfo
status: observed
---

# Samsung Keyboard's Chinese candidates don't appear at the text cursor

📱 Samsung SM-S731B · Android 17 (One UI 9), DeX on a monitor

- **Symptom:** when you type Chinese on a physical keyboard into an app that draws its own text, the candidate bar
  isn't under the text. Alt+Shift doesn't switch the language either.
- **Cause:** for the bar, two things. The app never reported where its cursor is. When it did, the keyboard's
  request arrived for a connection the app had just replaced, and the keyboard didn't ask again.
- **Fix:** none confirmed. In the app: report the cursor's position when the keyboard asks, and don't restart
  the input connection just after a field gets focus. This is built but wasn't seen to work.

## What to do

These steps are for apps that draw their own text fields. They are built but were not seen to work with Samsung
Keyboard.

1. Answer
   [`InputConnection.requestCursorUpdates`](https://developer.android.com/reference/android/view/inputmethod/InputConnection#requestCursorUpdates%28int%29)
   and send a `CursorAnchorInfo` with the cursor's position on screen. Send it again when the window moves.
2. Pass Alt+Shift, Shift+Space and the language key to the keyboard app before you handle them. An app that takes
   all hardware keys first keeps them from the keyboard.
3. Avoid calling `restartInput` just after a field gets focus. The lost request came about two seconds after such a
   restart.

## How to check

Run `adb logcat` while you focus the field. The dropped request appears as
`requestCursorUpdates on inactive InputConnection`.

## Tested on

- One device with an external monitor. Samsung Keyboard ran on the phone's display while the app was on the
  monitor; whether that matters is unknown.
- Where the bar appeared instead was not recorded.
- Whether the keyboard asks again while you compose Chinese text was not checked.

**Also searched as:** updateCursorAnchorInfo · honeyboard · pinyin · Chinese input · candidate window
