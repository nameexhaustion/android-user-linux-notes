---
component: Wayland compositors that send a drag to every data device of a client
status: workaround-tested
---

# Firefox closes when you drag a tab to another window on a Wayland compositor

Firefox for Linux on Wayland · Android device or computer not recorded

- **Symptom:** Firefox exits every time a tab is dropped on another of its windows. It prints `unknown object
  (0xff000004), message error(ous)`.
- **Cause:** Firefox has two `wl_data_device` objects, one from GTK and one of its own. The compositor sent the
  drag to both but remembered only one of the two offers. When Firefox finished the other one, the compositor
  answered with the error `invalid_finish`, which ends the connection.
- **Fix:** in the compositor: send a drag to only one data device per client, the newest. Weston and Mutter do
  the same.

## What to do

1. When a drag enters a surface, find the client's most recently created `wl_data_device`. Send `data_offer`,
   `enter`, `motion`, `leave` and `drop` to that one only.
2. Keep a dropped offer valid until the client finishes or destroys it, even if the drag's source has gone.
   Firefox may finish it later than that.
3. Send `invalid_finish` only for an offer that wasn't dropped or accepted, as the protocol says.

## How to check

Run Firefox with `WAYLAND_DEBUG=1` and drag a tab. Two `enter` events for one drag, on different
`wl_data_device` objects, are the fault.

## Tested on

- xp's compositor, October 2026. A test client with two data devices passes. The record of the fix doesn't name
  a run with Firefox afterwards.
- Weston's and Mutter's behaviour comes from that record and wasn't checked again for this page.

**Also searched as:** `wl_data_offer.finish` · drag and drop · tab drag
