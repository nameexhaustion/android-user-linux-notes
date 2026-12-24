---
component: Wayland compositors that ask for server-side decorations but draw none for dialogs
status: reproduced
---

# Qt dialogs have no title bar or close button on a Wayland compositor

Qt on Wayland · seen with qBittorrent's About window

- **Symptom:** a Qt dialog opens without a title bar, and nothing on it closes it.
- **Cause:** the compositor answers "server-side decorations" for every window, so Qt draws none. For dialogs,
  which it shows inside their parent's window, the compositor draws none either.
- **Fix:** in the compositor: answer `client_side` for dialogs in `zxdg_toplevel_decoration_v1`, and answer
  again when a window becomes a dialog.

![A download program with its About dialog in front, twice. On the left the dialog is a bare box with nothing to close it. On the right it has a title bar with a close button.](assets/qt-dialog-no-title-bar.svg)

*Illustration with an invented program.*

## What to do

This applies to compositors that leave the title bar to something else, such as Android's own window frame, or
that draw none.

1. Treat a toplevel as a dialog if it has a parent, or if it is marked modal through `xdg_dialog_v1`. The
   `xdg_dialog_v1` object alone means nothing,
   [see below](#a-main-window-is-placed-like-a-dialog).
2. For a dialog, send `zxdg_toplevel_decoration_v1.configure` with `client_side`. For other windows keep
   `server_side`.
3. **Check again when the parent or the modal mark changes,** and send a new mode with a new
   `xdg_surface.configure`. Qt creates the decoration object first and sets the parent afterwards, so the first
   answer is always for an ordinary window.

### A main window is placed like a dialog

GNOME Software 50 opened at its own size in the middle of the screen, with black on both sides. The compositor took
every window with an `xdg_dialog_v1` object for a dialog. GTK 4.22 creates that object for all its windows and calls
`unset_modal` on main windows.

Only `set_modal` makes a window without a parent a dialog. Keep that rule, because Qt 6.10 shows modal dialogs without
a parent. Kdenlive's Quick Setup is one: stretched to the whole window, it drew its contents in a corner. A GTK dialog
that isn't modal has a parent, so step 1 still finds it.

## How to check

Run the program with `WAYLAND_DEBUG=1` and open the dialog. The fault is there if the last mode sent before it
appears is 2 (server-side).

## Tested on

- xp's compositor, November 2026. A test client covers the late parent and the modal mark. A run with
  qBittorrent after the change isn't in the record, and the device wasn't recorded.
- GNOME Software 50 with GTK 4.22 on a Honor YLE-W09 tablet, 26 October 2026: it fills its window once only the modal mark
  counts. Kdenlive's Quick Setup was centred on a tablet and on an OPPO CPH2343 on 6 October 2026. It wasn't run again
  after the later change, which a test client covers.
- GTK 3 asks for decorations through another protocol, `org_kde_kwin_server_decoration`, which this doesn't cover. A
  compositor that answers it wrongly [keeps a CPU core busy](gtk3-busy-loop-kde-decoration-request.md).

**Also searched as:** xdg-decoration · no close button · Kdenlive Quick Setup
