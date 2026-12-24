---
devices: [TB522FU]
component: Wayland compositors that manage X11 windows through Xwayland, _NET_WM_STATE_HIDDEN
status: reproduced
---

# An X11 Chromium or Electron window is frozen and takes no input after it is shown again

▤ Lenovo TB522FU · Android 16 or 17 (ZUXOS) · Snapdragon 8 Elite · Adreno 830

- **Symptom:** an Electron app under Xwayland is hidden and shown again, or its picture moves to a new surface. The picture
  stays frozen, and clicks and scrolling are lost.
- **Cause:** the compositor had set `_NET_WM_STATE_HIDDEN` on the window while it wasn't shown, and didn't clear it afterwards.
  Chromium takes such a window for a covered one and stops drawing.
- **Fix:** in the compositor: clear `_NET_WM_STATE_HIDDEN` whenever an X11 window is shown again. Tested with Xwayland and a small
  X11 window, not with the frozen app.
  - **Workarounds for users:** focus another window, then go back to the frozen one.

## What to do

1. When a window gets a visible surface again, send the new state to X11 windows too. It is easy to miss: Wayland windows learn
   it from the `suspended` state of `xdg_toplevel` version 6, and code that updates only those skips every X11
   window.
2. Don't set `_NET_WM_STATE_HIDDEN` just because a window has lost its surface for a moment. Chromium's X11 code
   treats it as minimized, so an app that minimizes to the tray may remove its window. This comes from reading the code and wasn't
   seen.
3. Look for every path that writes the window's state while it is hidden. A resize or a change of focus was enough.

## How to check

While the window is visible but frozen, run this and click it:

```sh
xprop _NET_WM_STATE
```

With this fault the list contains `_NET_WM_STATE_HIDDEN`. If the click isn't noticed, find the window's id with
`xwininfo -root -tree` and use `xprop -id <id> _NET_WM_STATE`.

For a test without Chromium: show an X11 window, take its surface away, resize it, and give the surface back. The state must be
gone.

## Details

The ChatGPT desktop app froze like this at least twice in split screen. Its window had X11's input focus and
`_NET_ACTIVE_WINDOW` pointed to it, so focus alone doesn't rule this fault out. Input sent while it was frozen wasn't
delivered later. Focusing the other half and coming back helped because that made the compositor write the state again.

## Tested on

- The fault: ChatGPT's desktop app in xp's compositor, on 28 November 2026.
- The fix: an automatic test with a real Xwayland. The state was cleared with the fix and stayed without it. The app
  itself wasn't tried again.
- Other compositors weren't checked.

**Also searched as:** occluded · frozen window · ignores input · minimize to tray
