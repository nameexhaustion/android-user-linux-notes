---
devices: [PKM110]
component: X11 window managers and compositors with Xwayland
status: workaround-tested
---

# LibreOffice takes no typing after its Welcome dialog closes under Xwayland

📱 OPPO PKM110 · Android 16 (ColorOS 16) · LibreOffice's X11 interface

- **Symptom:** a dialog of an X11 program closes, and the window behind it looks active but ignores the keyboard. Other
  X11 programs, such as `xterm`, still work.
- **Cause:** the program gave its dialog the keyboard focus itself. When the dialog goes, X11 moves the focus to the root
  window. The window manager still believes that the main window has it, and does nothing.
- **Fix:** in the window manager or compositor: when the focus lands on the root window, give it back to the active
  window.

## What to do

1. **Give the focus to the dialog itself** when it opens, not to its parent window.
2. **Listen for `FocusIn` on the root window.** Act on the details `Inferior`, `PointerRoot` and `None`, with the mode
   `Normal` or `WhileGrabbed`.
3. **If an X11 window should have the keyboard at that moment,** call `SetInputFocus` for it again. Don't rely on your own
   record of who has the focus.

Both halves are needed. Without the first, a dialog gets no keys. Without the second, the focus stays on the root window.

## How to check

Start LibreOffice with a new profile, so that the Welcome dialog appears over the document. Close it with Escape, click
into the document and type.

## Tested on

- The fault was met on a tablet whose model wasn't recorded, and repeated on a computer with a test program.
- 📱 OPPO PKM110, 8 October 2026: with both changes, typing worked after the Welcome dialog had closed.

## References

- [Input focus](https://www.x.org/releases/current/doc/libX11/libX11/libX11.html#Controlling_Input_Focus) in the Xlib
  manual, on what happens when the focused window goes away

**Also searched as:** RevertToParent
