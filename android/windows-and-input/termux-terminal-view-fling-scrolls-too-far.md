---
component: Termux terminal-view 0.118.3 (TerminalView)
status: observed
---

# A quick swipe scrolls much too far and stops abruptly in a terminal built on Termux's TerminalView

Any Android version · terminal-view 0.118.3

- **Symptom:** you flick through a terminal's scrollback. The text races past, farther than in any other app, moves in whole
  lines and stops after a moment. Another flick during that time is ignored.
- **Cause:** `TerminalView` gives Android's `Scroller` a quarter of the finger's speed in pixels per second, and then takes the
  distance it returns as a number of **lines**, not pixels.
- **Fix:** in the app: run the fling yourself, in pixels at the finger's full speed, and divide by the height of a line. Built,
  not tried on a device.

## What to do

`TerminalView` is final, so xp replaces the `Scroller` in it by reflection and moves the scrollback itself:

1. Start a `Scroller` with the finger's full speed in pixels per second.
2. In each frame, add the pixels moved to a remainder, scroll by the whole lines in it, and keep the rest.
3. Stop at either end of the scrollback yourself. A `Scroller` that is given limits spreads its whole time over the shorter
   way, and creeps.
4. End the glide when a finger or button goes down, on the wheel, a key, a paste or a resize, and when a program takes over the
   mouse or the alternate screen. Let a new flick start at once.
5. Leave Termux's own fling to programs that track the mouse. They get wheel events, which have no pixels.

**Correcting only the numbers isn't enough.** The glide then lasts about 2 seconds, and Termux's code ignores a second
flick during it, works against the finger, and pulls the view back up after a key.

**A crash to avoid:** the fling reads the terminal's session before it checks whether it has ended. If your app detaches the
session during a fling, stop the fling first and detach in a message posted after it. This was found by reading the code.

## Details

Worked out from the code and Android's formula, on a screen with 2.5 pixels per dp and lines 40 pixels high (assumed):

| Flick at 5000 pixels per second | Distance | Time |
|---|---|---|
| `TerminalView` | 146 lines, about 5800 pixels | 333 ms |
| An Android list | 1618 pixels, about 40 lines | 924 ms |

The scrollback's length limits the distance, so a short one hides the fault.

## Tested on

- The library's code and bytecode were read on 24 December 2026. The distances of Android's `Scroller` were measured with a small
  program on an Honor YLE-W09 (Android 17). The terminal's own were calculated.
- The fix passed tests on a computer. Its feel, distance and time weren't checked on a device.
- Whether Termux chose this speed on purpose wasn't looked up, so take the fix as one for your own app.

## References

- [termux-app](https://github.com/termux/termux-app), which contains `terminal-view`

**Also searched as:** momentum scrolling · inertia · OverScroller · terminal emulator · doScroll
