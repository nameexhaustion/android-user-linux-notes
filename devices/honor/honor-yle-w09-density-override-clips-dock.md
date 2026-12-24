---
devices: [YLE-W09]
component: Android display density override on MagicOS
status: workaround-tested
---

# A density override cuts off the dock and pushes apps up on the Honor YLE-W09

▤ Honor YLE-W09 · Android 16 · PC mode, with an HDMI monitor

- **Symptom:** the dock's icons are cut off at the top. An empty strip lies along the bottom of the screen, and
  apps end above it. Windows on a monitor are larger than before.
- **Cause:** the display density had been set to 340 instead of the tablet's 400. Android then counts the
  screen as a very large one and reserves 120 pixels for a navigation bar that gesture navigation doesn't show.
- **Fix:** none known.
  - **Workarounds for users:** run `adb shell wm density reset`. The strip went away at once.

![The bottom of the tablet's screen twice. With the density override, an empty strip lies under the dock's icons, which are cut off at the top, and the app above ends higher. After the reset the icons are whole.](assets/density-override-dock.svg)

*Illustration. The heights of the strip and the dock are to scale; the icons and the app are invented.*

## What to do

1. Run `adb shell wm density`. An `Override density` line means that something changed it.
2. Run `adb shell wm density reset`.
3. Close and reopen apps that still look wrong. One that was open during the reset kept the old density.

If you want a different density, stay at 342 or above. That limit is calculated from the numbers below, not
tested. Android's own display size setting can probably cause the same thing.

## How to check

`adb shell cmd overlay lookup --verbose android android:dimen/navigation_bar_height` shows which value Android
picked. With the fault it is the one for `sw900dp`.

## Details

| | Density 340 | Density 400 |
|---|---:|---:|
| Smallest screen width | 904 dp | 768 dp |
| Space reserved at the bottom, landscape | 120 px | 0 px |

MagicOS hides the bar by setting its height to one pixel or zero, but only in resources for screens up to
600 dp. Android's own value for screens of 900 dp and more, 56 dp, takes precedence over them. The dock's window
is 227 pixels tall and moves its content up by the reserved space, so the icons leave the window at the top.

MagicOS lays floating windows out as if the density were 400 and shrinks the result. At 340 they come out about
1.18 times larger.

## Tested on

- One tablet, after a restart. What set the density to 340 is unknown.
- PC mode stayed on through the reset, and nothing set 340 again.

**Also searched as:** `display_density_forced` · taskbar · MagicPad 4 · dpi
