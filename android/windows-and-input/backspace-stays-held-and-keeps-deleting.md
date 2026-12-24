---
devices: [YLE-W09]
component: Apps that forward key presses to another program or device
status: reproduced
---

# Backspace stays held down and repeats after you let go

▤ Honor YLE-W09 · Android 17 (MagicOS 11)

- **Symptom:** in a terminal, remote desktop or remote-control app, a key goes on repeating after you let go. Later
  presses of the same key may do nothing.
- **Cause:** the press and the release took different routes, so the far side saw only the press.
- **Fix:** in the app: decide the route when the key goes down, and send its release the same way.
  - **Workarounds for users:** press and release the key again, or reconnect.

## What to do

Two ways to lose a release were found:

| Where it happens | How the release gets lost | What to do |
|---|---|---|
| A physical keyboard while a soft keyboard app is active | The keyboard app lets the press through and keeps the release. Gboard did this with Backspace | Take hardware keys in `dispatchKeyEventPreIme`, before the keyboard app |
| Remote control with two ways to send a key: a virtual keyboard (uinput) and `injectInputEvent` | The app chooses by the state of Shift or Ctrl, and that changes while the key is down | Store the route for each pressed key and reuse it |

A third way needs two displays: [another app opens on the second one](held-key-repeats-after-switching-to-app-on-other-display.md)
while a key is down.

**For the first case:**

1. A hardware key has a scan code above 0 and no `FLAG_SOFT_KEYBOARD`.
2. Send it past the keyboard app, but leave system keys such as Back and volume to Android.
3. Give it to the keyboard app only where that app needs it: while the soft keyboard is on the screen, for Chinese,
   Japanese or Korean input, and for the shortcuts that switch languages.
4. Whatever you decided for the press, never give the release to the keyboard app if you have already passed on the
   press.

Gboard on a phone also sends soft keys with scan codes. See [Gboard types 7 instead of
&](gboard-types-7-instead-of-ampersand.md).

## How to check

On the receiving device, `adb shell getevent -l` shows whether a virtual keyboard's key is still down, and `adb shell
dumpsys input` lists keys that are down. In the first case, log the action of every key your app gets.

## Details

A press sent through uinput with a release that was injected kept `KEY_BACKSPACE` down for 6 seconds, until the
virtual keyboard was removed. With both events on the same route, the key was released normally.

## Tested on

- **Remote control:** reproduced on the YLE-W09 on 10 December 2026, by sending the two messages that the app would
  send. That a text editor then deletes repeatedly follows from Android's key repeat and wasn't watched. The fix was
  built, not run.
- **Gboard:** seen in October 2026 with Claude Desktop in xp. The device wasn't recorded, and neither was a test after
  the change.

**Also searched as:** stuck key
