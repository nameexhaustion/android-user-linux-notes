---
devices: [YLE-W09]
component: Xwayland, with a Wayland output smaller than its windows
status: workaround-tested
---

# Clicks in X11 apps land above and to the left of the pointer in a large Xwayland window

▤ Honor YLE-W09 · Android 16 (MagicOS 10), with an external monitor

- **Symptom:** in an X11 app, the pointer is in the right place, but clicks near the right and bottom edges land
  above and to the left of it.
- **Cause:** X11 keeps the pointer inside its screen. The compositor had told Xwayland that the screen was smaller
  than the app's window, so positions beyond it were cut off.
- **Fix:** in the compositor: report an output at least as large as the largest X11 window.
  - **Workarounds for users:** try a smaller window.

![Two windows with the pointer near the bottom right corner. On the left the X screen is smaller than the window, and the click lands on its edge, above and left of the pointer. On the right the click lands at the pointer.](assets/xwayland-click.svg)

*Drawn from measured values: the pointer was at (3416, 1990) and the click arrived at (2999, 1783). The
right side reuses the first position.*

## What to do

These steps are for Wayland compositors that run Xwayland without a real screen of matching size.

1. Take the width and the height separately. For each, use the larger of the display and the largest X11 window,
   in X11 coordinates.
2. Send that size in the `wl_output` mode and in `xdg_output`.
3. Send it again when a window grows past it, or when the largest window closes.

## How to check

Run `xev` in a large window and move the pointer to the bottom right corner. If the coordinates stop growing before
the corner, compare them with the screen size from `xdpyinfo`.

## Details

The Android system laid the window out at the tablet's density and drew it smaller on the monitor. The X11 window was
therefore 3469 × 2403 pixels, on an X screen of 3000 × 1784.

A compositor that shrinks a window below the app's minimum size can cause the same thing. An 800-pixel-wide window
drawn at 0.6 needs 1,333 X units. Size the X screen from the window's pixels divided by that scale. This case was
found by calculation and a unit test, not on a device.

## Tested on

- `xev` on the YLE-W09. After the change the screen grew with the window and `xev` followed the pointer to the bottom
  edge.
- Parsec for Linux, where the fault was first seen, was not tried again.

## References

- X server: [merge request 2119](https://gitlab.freedesktop.org/xorg/xserver/-/merge_requests/2119), open since December 2025, removes the limit that
  moves these clicks. Its example is a window partly outside the screen.

**Also searched as:** X screen size · pointer clamped · freeform
