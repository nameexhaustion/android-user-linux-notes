---
devices: [YLE-W09]
component: Apps that capture the pointer while a mouse button is down
status: workaround-tested
---

# A mouse drag lets go by itself when the app captures the pointer

▤ Honor YLE-W09 · Android 16 (MagicOS 10), with a monitor and a mouse

- **Symptom:** you drag a window in a remote desktop, and after a fraction of a second it stops following the mouse,
  although you still hold the button.
- **Cause:** the app calls `requestPointerCapture()` during the drag. When the capture starts, Android sends
  `ACTION_CANCEL` to the view's mouse gesture. The app takes that for a release.
- **Fix:** in the app: if a capture was just requested, don't release the buttons on that cancel. Let the captured
  events release them.

## What to do

This is for remote desktops, virtual machines and other apps that pass a mouse on to another program. The program at
the other end can lock the pointer at any time, also with a button down.

1. Remember when you have called `requestPointerCapture()`.
2. When `ACTION_CANCEL` arrives and a capture was requested or is active, keep the pressed buttons as they are and
   hand them to your `onCapturedPointerEvent` code.
3. There, compare `getButtonState()` with what you hold, and send the release when a bit goes away.
4. Release everything if the capture never comes: the lock was withdrawn, the window lost focus, the view was
   detached, or the mouse hovers without a capture. Otherwise a button stays down.
5. Any other `ACTION_CANCEL` still means release.

## How to check

Log the button state, `ACTION_CANCEL` and `onPointerCaptureChange`. With this fault the cancel comes right when the
capture starts, while `adb shell getevent -l` still shows the button down.

## Details

The mouse's button was down for 1.3–2.5 s each time. The remote desktop locked the pointer 160–320 ms into the drag.
The false release ended the drag there, and it gave the lock back 50–60 ms later.

## Tested on

- Parsec for x86 Linux in xp, November 2026. A user confirmed that the drag holds with steps 1–3.
- Step 4 was added afterwards and only built.

**Also searched as:** pointer lock · drag stops
