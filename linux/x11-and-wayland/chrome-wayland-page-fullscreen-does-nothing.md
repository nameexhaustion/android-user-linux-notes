---
devices: [PKM110]
component: Wayland compositors without the fullscreen capability in xdg_toplevel.wm_capabilities
status: workaround-tested
---

# YouTube's fullscreen button does nothing in Chrome on a Wayland compositor

📱 OPPO PKM110 · Android 16 (ColorOS 16) · Dimensity 8350

- **Symptom:** a page's fullscreen button, or `requestFullscreen()`, does nothing in Chrome for Linux.
  Maximizing the window works.
- **Cause:** the compositor's list of what it can do, `xdg_toplevel.wm_capabilities`, leaves out fullscreen.
  Chrome then never asks for it.
- **Fix:** in the compositor: include `fullscreen` in the list, and answer `set_fullscreen`.

## What to do

1. For clients that bind `xdg_wm_base` version 5 or later, send `wm_capabilities` before the first configure,
   with `fullscreen` (3) in the array besides what else you support.
2. On `set_fullscreen`, send a configure with the screen's size and the `fullscreen` state. On
   `unset_fullscreen`, send one without the state.

## How to check

Start Chrome with `WAYLAND_DEBUG=1` and press the button. With this fault, no `set_fullscreen` appears in the
output. Chrome also logs `Check failed: fullscreen == IsFullscreen() (1 vs. 0)` from
`desktop_window_tree_host_platform.cc`.

## Tested on

- Chrome 161 (dev) in xp's compositor, on 14 December 2026. After the change YouTube's button and a test page
  worked, and Esc brought the tabs back.
- Fullscreen in GTK apps wasn't checked.

**Also searched as:** YouTube fullscreen
