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
- **Fix:** run the fling in pixels at the finger's full speed. Divide by the height of a line and keep the remainder.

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

## Reuse lines during a fast glide

Termux draws the whole screen again each time the top line changes. On Android 10 (API 29) or later, an app can
record each line's drawing commands in a `RenderNode`. At build time, xp redirects the call to Termux's renderer
in `TerminalView.onDraw`. It keeps one screenful of nodes. Replay the lines still in view at their new positions
and record only the incoming lines in the slots that just became free.

- Reuse lines only while the whole screen shows scrollback during one glide. Draw normally for live lines,
  selection, reverse video or a canvas without hardware acceleration.
- Drop the cache on new output, a resize, a change of renderer, terminal, buffer or colours, or when the glide ends
  or the view detaches. Compare colours with a saved copy. The same palette can change in place.
- Leave the recordings intact when dropping the cache. Android may still use them to draw the last frame.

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
- The fling and pixel scrolling passed tests on a computer. On 28 December 2026 a test driver started flings in a
  debug build of xp on the same tablet. It used a synthetic terminal with 176 columns and 48 lines of coloured and
  bold text, wide characters and combining marks. No Linux program ran in the terminal.

Reusing lines saved a third to half of the CPU time. The table gives the median for the whole xp process per
fling. Each case had one warm-up and three measured flings.

| Starting speed | Redraw every line | Reuse lines | CPU time saved |
|---|---|---|---|
| 12,000 pixels/s | 1,060 ms | 702 ms | 33.8% |
| 32,000 pixels/s | 3,258 ms | 1,583 ms | 51.4% |

At one saved position from each fling speed, `PixelCopy` captured identical images with caching on and off.
A separate check moved the view 185 pixels in one step. The images still matched after xp reused 42 lines and
drew 6 new ones. Adding a line and calling `onTextChanged` cleared the cache.

The tests ran in a fixed order. The refresh rate during each glide was unknown. These runs didn't check how a
finger flick felt, how far or how long it went, how smoothly frames appeared or how much power the tablet used.

## In Termux itself

- The quarter of the speed is in [Termux's first public commit](https://github.com/termux/termux-app/commit/a18ee58f7), from 2015,
  without a reason, and was still in the main branch on 25 December 2026.
- On 25 December 2026 the open pull request [termux/termux-app#5443](https://github.com/termux/termux-app/pull/5443) proposed making `TerminalView` scroll and glide in
  pixels at the finger's full speed. Its author reports testing it on a device. It wasn't tried for this page. If it is merged,
  prefer it to replacing the `Scroller`.
- Older requests: [smooth scrolling](https://github.com/termux/termux-app/issues/118) and
  [stopping a glide with a touch](https://github.com/termux/termux-app/issues/1990).

## References

- [termux-app](https://github.com/termux/termux-app), which contains `terminal-view`

**Also searched as:** momentum scrolling · inertia · OverScroller · terminal emulator · doScroll · scrolls line by line
