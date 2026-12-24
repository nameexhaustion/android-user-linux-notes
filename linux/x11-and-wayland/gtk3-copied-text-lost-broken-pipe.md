---
component: Clipboard managers and Wayland compositors that read a GTK 3 selection
status: reproduced
---

# Text copied in Firefox or another GTK 3 app never reaches the clipboard bridge ("Broken pipe")

GTK 3 on Wayland · seen with Firefox

- **Symptom:** you copy text in Firefox or another GTK 3 app. The clipboard manager, or the system outside the
  compositor, gets nothing. The app reports "Broken pipe".
- **Cause:** GTK 3 sets the same selection twice for one copy, the second time after adding the type
  `SAVE_TARGETS`. A compositor that cancels its first read and asks again loses the text: GTK writes it into
  the first pipe, which is closed by then. Why the second request stayed empty wasn't traced.
- **Fix:** in the compositor or clipboard bridge: if the new selection has the same source as the current one,
  keep the read that is running.

## What to do

1. On `wl_data_device.set_selection`, compare the source object with the current selection.
2. **Same source:** don't send `cancelled` to it, don't close the pipe you are reading, and don't send another
   `send` request.
3. **Different source:** cancel the old read and start a new one.
4. **Two types of one copy,** such as an image and its text: ask for the second after the first has arrived. GTK before
   3.24.14 keeps only one unanswered request and closes the pipe of the earlier one. Later versions queue them. This was
   read in GTK's source, not tested.

## How to check

Run the app with `WAYLAND_DEBUG=1` and copy something. GTK 3 calls `set_selection` twice with the same
`wl_data_source`. If two `send` events follow and the first pipe is closed early, this is the fault.

## Tested on

- xp's compositor, October 2026, with copies from Firefox to Android's clipboard. The device wasn't recorded.
- A test client that behaves like GTK 3 fails without the change and passes with it. A run with Firefox after
  the change isn't in the record.
- GTK 4 wasn't checked.

## References

- GTK: `gdk_wayland_selection_request_target` in
  [3.24.13](https://gitlab.gnome.org/GNOME/gtk/-/blob/3.24.13/gdk/wayland/gdkselection-wayland.c) and
  [3.24.14](https://gitlab.gnome.org/GNOME/gtk/-/blob/3.24.14/gdk/wayland/gdkselection-wayland.c)

**Also searched as:** EPIPE · copy does nothing
