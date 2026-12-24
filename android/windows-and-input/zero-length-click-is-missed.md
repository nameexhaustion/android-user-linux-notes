---
devices: [YLE-W09]
component: apps that sample the mouse button once per frame
status: workaround-tested
---

# Parsec's menus ignore a tap from an on-screen trackpad

▤ Honor YLE-W09 · Android 17 (MagicOS 11)

- **Symptom:** a tap on an on-screen trackpad moves the pointer and clicks elsewhere, but Parsec's menus
  stay closed. A physical mouse opens them.
- **Cause:** the trackpad sent the press and the release at the same instant. An app that looks at the
  button's state once per frame never sees it pressed.
- **Fix:** in the trackpad app, or whatever sends the click: hold the button for 60 ms.
  - **Workarounds for users:** use a physical mouse.

![With press and release at the same instant the menu stays closed. With the press held for 60 ms it opens.](assets/parsec-trackpad-tap.svg)

*Illustration. The window and its menu are invented and don't copy Parsec's.*

## What to do

This applies to anything that makes clicks: a virtual trackpad, a uinput device or a remote desktop tool.

1. Send the press now and schedule the release 60 ms later. A physical click lasts about 60–100 ms.
2. For a double click, leave 40 ms between the two clicks.
3. Send a waiting release before any other input: a move, a scroll, the next click. Do the same before the
   trackpad closes or switches to another window. Otherwise the button can stay down.

## How to check

Compare a physical click with the synthetic one. If only the physical click works, look at the event
times. Press and release with the same timestamp mean this fault.

## Tested on

- Parsec for Linux in xp. Both ways of sending the click failed before the change, through adb and inside the
  app, and both opened the menus afterwards.
- Sending a waiting release before other input was changed once more after that check and not retested.

**Also searched as:** synthetic click · injected click · tap to click · SDL
