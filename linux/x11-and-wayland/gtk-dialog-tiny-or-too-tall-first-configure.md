---
component: Wayland compositors that fill the screen with every new window
status: workaround-tested
---

# A GTK dialog shows as a dot or much too tall when the compositor sizes it in the first configure

GTK 3 on Wayland · seen with Firefox's Troubleshoot Mode prompt on an Android tablet

- **Symptom:** on a compositor that gives new windows the whole screen, a dialog appears as a single dot, or at
  its own width with the height of the screen.
- **Cause:** at a configure, GTK saves the size its window had before, to return to later. Before the first
  configure that is 1×1. If the compositor first asks the window to fill the screen and then says "your own
  size", GTK goes back to 1×1.
- **Fix:** in the compositor: send 0×0 in the first configure, and decide between dialog and full screen when
  the first buffer arrives.

![The same dialog three times in the middle of a window. First it is a single dot, marked with a ring. Then it is as tall as the window and mostly empty. Last it is a small box that fits its contents.](assets/gtk-dialog-dot-or-tall.svg)

*Drawn from measured sizes: a window of 1066×621, and a dialog of 400×621 instead of 400×133. The dot is drawn larger
than it is, and the ring only points to it. The contents are invented.*

## What to do

For compositors on phones, tablets and kiosks, and tiling ones:

1. Send the first `xdg_toplevel.configure` with a size of 0×0. The app then draws at the size it wants.
2. At the first commit with a buffer, read `set_max_size` and the parent. Firefox sets its maximum size only
   there. Both sizes apply at the commit, so don't act on the request itself.
3. **A dialog:** show it at its own size.
4. **A window that should fill:** send the fill size now, and don't show the first frame. Wait for the matching
   acknowledgement and the next commit, 500 ms at most.
5. Keep sending frame callbacks while you hold the first frame back. GTK paints the next one only after it gets
   them.

If the window asked for full screen itself, say so in the first configure.

## How to check

`WAYLAND_DEBUG=1 firefox --safe-mode` shows the order: first the configure, then `set_max_size` with the first
buffer.

## Details

| First configure | Then, for the dialog | Result |
|---|---|---|
| Fill, 1066×621 | 0×0 | 1×1, a dot |
| Fill, 1066×621 | The size it has | 400×621, mostly empty |
| 0×0 | Nothing more | 400×133, as Firefox asks |

A size of 400×0 changes nothing, because GTK takes a size only if both numbers are above zero.

Holding back the first frame cost no measurable time: on a computer, a terminal window appeared after about
1,260 ms either way.

## Tested on

- Firefox, Chrome and xfce4-terminal in xp's compositor, on 30 September 2026. The model of the tablet wasn't
  recorded.
- GTK 4 and Qt weren't tested.

**Also searched as:** 1x1 window · tiling compositor · kiosk · frame callback
