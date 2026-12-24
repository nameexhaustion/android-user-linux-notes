---
devices: [CPH2343]
component: Wayland compositors that turn touch into a pointer for Xwayland
status: workaround-tested
---

# Tapping a button does nothing in X11 apps under Xwayland, though a mouse click works

📱 OPPO CPH2343 · Android 13 (ColorOS 13) · Snapdragon 695 · Adreno 619

- **Symptom:** on a compositor that turns a finger into a mouse pointer, buttons in X11 apps go down when tapped
  but never act.
- **Cause:** the compositor sends "pointer left" as the finger lifts. Xwayland handles that at once but queues
  mouse button events, so the app sees the pointer leave before the button is released.
- **Fix:** in the compositor: don't send `wl_pointer.leave` to Xwayland when a finger lifts. Leave the pointer
  where it was, as a mouse would.

## What to do

1. On finger up, send the button release and a `frame` event, and keep the pointer focus on the X11 window.
2. Send `leave` only when the pointer enters another surface.
3. Wayland clients can still get their `leave` at once, for example to end a hover effect.

## How to check

Run `python3 -m tkinter` with `DISPLAY` set to Xwayland and tap "Click me!". With this fault the button's text
doesn't change.

## Tested on

- Tk on the CPH2343 in xp's compositor, October 2026. After the change "Click me!" and "QUIT" worked by touch,
  and so did buttons and menus of a Java Swing program.
- Touch sent as `wl_touch` instead of a pointer wasn't tested with Xwayland.

**Also searched as:** touch to pointer · Tk button · tap ignored · touchscreen
