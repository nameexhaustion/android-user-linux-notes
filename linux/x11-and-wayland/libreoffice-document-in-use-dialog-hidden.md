---
devices: [PKM110]
component: Wayland compositors that give each window its own screen, and GTK 3
status: workaround-tested
---

# LibreOffice's "Document in Use" dialog is hidden behind an empty start window

📱 OPPO PKM110 · Android 16 (ColorOS 16) · also seen on a tablet whose model wasn't recorded

- **Symptom:** you open a document that another LibreOffice already has open. Only an empty start window shows. The
  "Document in Use" question is in a window of its own behind it.
- **Cause:** LibreOffice asks before its start window is shown. GTK 3 names a dialog's parent only if that parent is
  already on screen, and never corrects it later. The compositor sees two unrelated windows and puts the newer one in
  front.
- **Fix:** in the compositor: when a window appears, move a dialog that the same app has just shown on top of it.

## What to do

This applies to compositors that show every window full screen or in an Android window of its own.

When a window without a parent appears, look for a dialog of the same client that has a view of its own. Move it into the
new window's view, above it, and give it the keyboard. Take a window as such a dialog if:

- its parent is the window that has just appeared; or
- it has no parent, was shown within the last 5 seconds, and is either marked modal through `xdg_dialog_v1` or of a fixed
  size (`set_min_size` equal to `set_max_size`).

The 5 seconds are xp's choice, and a guess: a main window of fixed size, followed quickly by a second window, would be
taken for a dialog. Don't count an `xdg_dialog_v1` object without the modal mark, because
[GTK 4 gives one to every window](qt-dialog-without-title-bar-xdg-decoration.md#a-main-window-is-placed-like-a-dialog).

## How to check

Start the program with `WAYLAND_DEBUG=1`. The fault is there if the dialog's `xdg_toplevel.set_parent` says `nil` and no
later one names the start window.

## Tested on

- LibreOffice 26.2 with its GTK 3 interface in xp, 6 October 2026: a second copy with a profile of its own opened the same
  document. The dialog was hidden on the tablet and on the PKM110.
- With the change, the dialog showed centred over the start window on the tablet, and Cancel worked. The PKM110 wasn't
  tried again.
- LibreOffice's other interfaces and other GTK 3 programs weren't tested.

**Also searched as:** `set_parent(nil)` · blank start centre · hidden dialog · unmapped parent · soffice
