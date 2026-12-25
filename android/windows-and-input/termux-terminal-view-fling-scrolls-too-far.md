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
2. In each frame, add the pixels moved to a remainder, scroll by the whole lines in it, and keep the rest. To show the rest
   too, see [below](#scroll-by-pixels-not-by-lines).
3. Stop at either end of the scrollback yourself. A `Scroller` that is given limits spreads its whole time over the shorter
   way, and creeps.
4. End the glide when a finger or button goes down, on the wheel, a key, a paste or a resize, and when a program takes over the
   mouse or the alternate screen. Let a new flick start at once.
   To let quick flicks add up as in Chrome, [add the old glide's starting speed](repeated-flicks-do-not-speed-up-scrolling.md).
5. Leave Termux's own fling to programs that track the mouse. They get wheel events, which have no pixels.

**Correcting only the numbers isn't enough.** The glide then lasts about 2 seconds, and Termux's code ignores a second
flick during it, works against the finger, and pulls the view back up after a key.

**A crash to avoid:** the fling reads the terminal's session before it checks whether it has ended. If your app detaches the
session during a fling, stop the fling first and detach in a message posted after it. This was found by reading the code.

## Scroll by pixels, not by lines

`TerminalView` stores only the number of its top line, so a slow drag moves in steps of a whole line too. xp moves the view up by
the remaining pixels (`translationY`) and draws the line that comes in at the bottom in a strip of its own. What to watch for:

- **The drag cancels itself.** A view that moves under the finger sees the finger stand still. Give it the finger's
  position as if the view had stayed where it was when the finger came down.
- **Touches below the moved view miss it.** Pass touches and wheel events in that gap on to it.
- **The strip can cost as much as the whole screen,** because Termux's renderer always draws every line. xp sets the number of
  lines to 1 for that one call.
- **Almost at the bottom isn't the bottom.** A view that rests a few pixels above it no longer follows new output. xp goes to
  the bottom from less than half a line away.
- **Show whole lines** while a program tracks the mouse or uses the alternate screen.

## Details

Worked out from the code and Android's formula, on a screen with 2.5 pixels per dp and lines 40 pixels high (assumed):

![Distance over time after the same flick at 5000 pixels per second. Termux's TerminalView races through 146 lines, about 5800 pixels, and stops after 0.33 seconds. An Android list glides 1618 pixels and slows down over 0.92 seconds.](assets/terminal-fling-curves.svg)

| Flick at 5000 pixels per second | Distance | Time |
|---|---|---|
| `TerminalView` | 146 lines, about 5800 pixels | 333 ms |
| An Android list | 1618 pixels, about 40 lines | 924 ms |

The scrollback's length limits the distance, so a short one hides the fault.

## Tested on

- The library's code and bytecode were read on 24 December 2026. The distances of Android's `Scroller` were measured with a small
  program on an Honor YLE-W09 (Android 17). The terminal's own were calculated.
- The fix passed tests on a computer. Its feel, distance and time weren't checked on a device.
- Scrolling by pixels passed the same kind of tests. Its smoothness wasn't checked on a device.

## In Termux itself

- The quarter of the speed is in [Termux's first public commit](https://github.com/termux/termux-app/commit/a18ee58f7), from 2015,
  without a reason, and was still in the main branch on 25 December 2026.
- An open pull request, [termux/termux-app#5443](https://github.com/termux/termux-app/pull/5443), makes `TerminalView` scroll and glide in
  pixels at the finger's full speed. Its author reports testing it on a device. It wasn't tried for this page. If it is merged,
  prefer it to replacing the `Scroller`.
- Older requests: [smooth scrolling](https://github.com/termux/termux-app/issues/118) and
  [stopping a glide with a touch](https://github.com/termux/termux-app/issues/1990).

## References

- [termux-app](https://github.com/termux/termux-app), which contains `terminal-view`

**Also searched as:** momentum scrolling · inertia · OverScroller · terminal emulator · doScroll · pixel scrolling · scrolls line by line
