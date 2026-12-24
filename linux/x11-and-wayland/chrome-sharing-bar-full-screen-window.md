---
component: Wayland compositors that show every top-level window full screen
status: workaround-tested
---

# Chrome's "is sharing your screen" bar fills the whole screen, and Hide does nothing

Chrome 154 for Linux in a compositor on Android

- **Symptom:** when you share the screen, Chrome's small bar with "Stop sharing" and "Hide" opens as a full-screen
  window. "Hide" has no effect.
- **Cause:** the bar is an ordinary top-level window of 371 × 62 with no parent and no app ID, so the compositor can't
  see what it belongs to. "Hide" asks the compositor to minimize it, and this one ignored that.
- **Fix:** in the compositor: show such a bar as a dialog of the window that the same program already has open, and
  carry out `set_minimized`.

![Chrome's small bar with the words Sharing your screen and the buttons Stop and Hide, twice. On the left it sits alone in an otherwise empty full-screen window. On the right it lies on Chrome's own window.](assets/chrome-sharing-bar-full-screen.svg)

*Illustration. The bar has its measured shape of 371×62. Its words are shortened, and the empty window around it is invented.*

## What to do

1. When a new top-level window has neither a parent nor an app ID, is small, and its client already shows a window,
   treat it as a dialog of that window.
2. On `xdg_toplevel.set_minimized`, hide the window. If you can't minimize, leave `minimize` out of `wm_capabilities`.

This concerns compositors that give each window the whole screen, such as those for phones, kiosks and tiling. A desktop
with floating windows shows the bar as it is meant to look.

## How to check

Start Chrome with `WAYLAND_DEBUG=1` and share the screen. The bar's `xdg_toplevel` gets no `set_parent` and no
`set_app_id`. A click on "Hide" sends `set_minimized`.

## Tested on

- xp's compositor on Android, 5 October 2026. The bar now shows inside Chrome's window. The device isn't noted.
- Other compositors were not tested.

**Also searched as:** `app_id` · ScreenCaptureNotificationUIViews
