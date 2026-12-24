---
devices: [TB336FU]
component: ZUI PC mode
status: workaround-tested
---

# Taps and captures go to a hidden screen in ZUI PC mode, which adds a second internal display

▤ Lenovo TB336FU · Android 15 (ZUI 17) · MediaTek MT6835 · Mali-G57 MC2

- **Symptom:** after you turn on PC mode, a tool that taps or mirrors display 0 works on the old screen,
  which you can't see.
- **Cause:** PC mode creates a second internal display on the same panel, with a new number each time.
  Display 0 stays, hidden and full screen.
- **Fix:** in the script or tool: look up the active display after every switch of the mode, and use it for
  both capture and input.

## What to do

**From adb,** list the displays with `adb shell dumpsys display`, find the second built-in one, and pass
its number:

```sh
adb shell input -d <id> tap <x> <y>          # taps, but doesn't move the focus there
adb shell input mouse -d <id> tap <x> <y>    # also moves the focus there
```

Without `-d`, `input tap` goes to display 0.

**In an app,** don't store the display's number and don't assume that the built-in screen is display 0.
Follow display changes. When PC mode ends, the extra display disappears.

## How to check

`adb shell settings get system zui_pc_mode` prints `1` in PC mode. `dumpsys display` then lists two
internal displays, the new one as "Built-in Screen". Switch the mode off and on again, and it comes back
with another number.

## Details

The new display has the panel's full 2560 × 1600 pixels. Its windows float, while display 0 still reports
full screen. Android's `screencap` shows the PC desktop.

The numbers seen were 65, 68 and 69 on one day, and 36 and then 37 on another. An overlay window made for
display 0 also appeared on the new display.

## Tested on

- ▤ Lenovo TB336FU, ZUI 17.0, in October and December 2026. In December, PC mode was switched with
  `adb shell settings put system zui_pc_mode 1` and `0`; the tile in the quick settings wasn't tried.
- The Desk mode of the ▤ Lenovo TB522FU is a different feature that keeps display 0.
- A monitor connected to the TB336FU wasn't tested.

**Also searched as:** extended desktop · scrcpy
