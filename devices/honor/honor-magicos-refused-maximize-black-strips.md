---
devices: [YLE-W09]
component: MagicOS refusing full screen, and Chrome's reaction to it on Wayland
status: workaround-tested
---

# Black strips appear along a Linux window's right and bottom edge after Maximize on Honor's MagicOS

▤ Honor YLE-W09 · MagicOS, PC mode and tablet mode

- **Symptom:** you press Maximize in Chrome's own title bar. The floating window stays as it is, but a narrow
  black strip appears along its right and bottom edges.
- **Cause:** MagicOS refuses the app's request for full screen. The app's Wayland compositor then sends
  Chrome the old size again, and Chrome draws itself slightly smaller than that.
- **Fix:** in the compositor: answer a refused Maximize with a size of 0 × 0, so that Chrome keeps its own.
  - **Workarounds for users:** maximize with the square button in Android's title bar instead.

![Two browser windows of the same size after Maximize was refused. With the same size sent again, a black strip runs along the right and bottom edge. With the size left to Chrome, the browser fills the window.](assets/refused-maximize-black-strips.svg)

*Drawn from measured values: the strips have their true width for this window. The page is invented.*

## What to do

This is for authors of Wayland compositors that show each Linux window in an Android window.

When a client sends `xdg_toplevel.set_maximized` and Android refuses, you still owe it a configure event. If
the client's window already fills the Android window:

1. Send the current states, including the tiled ones, with a width and height of 0. In xdg-shell this leaves
   the size to the client.
2. If the client then draws another size, send the exact size once.
3. Send real sizes again as soon as the Android window itself changes.

Do this only for a focused, mapped window that has acknowledged its last configure event.

Two other answers were worse:

| Answer to the refused request | Result in Chrome |
|---|---|
| Only a new configure serial | Chrome believes it is maximized. It grows to 907 × 611 and its title bar buttons are cut off |
| The exact size, sent again after Chrome has shrunk | The strips go away, but 2 of 11 recorded frames still had black edges |

**To make Maximize work instead,** open full screen yourself after the refusal:

- **Tablet mode, and phones:** start a new full-screen task from a service and move the window's content there. A start
  from the floating activity can stay floating.
- **PC mode** (`Settings.Global` `is_hn_desktop_mode` is 1): start the window's own task again with
  `FLAG_ACTIVITY_NEW_TASK`, `FLAG_ACTIVITY_NEW_DOCUMENT` and `FLAG_ACTIVITY_REORDER_TO_FRONT`, and with
  full-screen windowing mode in the launch options.

## How to check

Run Chrome with `WAYLAND_DEBUG=1`. After `set_maximized`, compare the size in the next `xdg_toplevel`
configure event with the one in `set_window_geometry`. The app's own log shows Android's answer to
`requestFullscreenMode`: `Fullscreen request denied by system policy.`

## Details

Chrome was told 887 × 591 logical pixels and set a window geometry of 869 × 573. In the full-resolution
screenshot, the strips were 35 pixels wide on the right and 36 at the bottom. Why Chrome subtracts 18 pixels
was not traced.

With the 0 × 0 answer, Chrome kept 887 × 591, and none of 45 recorded frames had a strip. A second build gave
the same result.

## Tested on

- Chrome for Linux in xp, which has its own Wayland compositor. The strips were seen in both modes. The
  measurements and the 0 × 0 answer were made in PC mode.
- The way to full screen in PC mode worked in 4 of 4 rounds of Maximize and Restore, and in tablet mode in the
  rounds that were tried.
- The Android version was not noted with the strip measurements. The tablet had MagicOS 11.0.0.108
  (Android 17) in the weeks before and after.
- 📱 Honor LDY-AN00, Android 17 (MagicOS 11), 14 December 2026: this phone refuses the request too. A new full-screen task
  from a service worked there in one round. Whether the strips appear wasn't checked.
- Samsung DeX refuses the same request. Whether the strips appear there was not checked. Other Linux programs
  were not checked either.

**Also searched as:** black border
