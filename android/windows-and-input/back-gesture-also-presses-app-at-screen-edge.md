---
devices: [TB522FU]
component: Apps that act on a touch at once, with gesture navigation
status: observed
---

# The Back gesture also scrolls or presses something at the edge of the app

▤ Lenovo TB522FU · Android 16 (ZUXOS 2.0), gesture navigation

- **Symptom:** you swipe in from the right edge to go back, and the page jumps, because the swipe also pressed the
  scrollbar.
- **Cause:** Android gives the app the start of the swipe. Only when it recognises the Back gesture does it send
  `ACTION_CANCEL`. An app that has passed the press on to another program can't take the scroll back.
- **Fix:** in the app: hold back a finger that lands in the gesture zone until it is clear what it does. Built, not
  tested on a device.

## What to do

This concerns apps that forward raw touches: remote desktops, games, and apps that show Linux windows. Ordinary
Android views wait before they react.

1. Read `WindowInsets.getInsets(WindowInsets.Type.systemGestures())`. It was 75 pixels on the left and right here.
2. If `ACTION_DOWN` lies in the left, right or bottom zone, store it and the following events. Insets are relative to
   the window, so convert the point with `getLocationInWindow`. That also covers floating and split windows.
3. On `ACTION_CANCEL`, drop what you stored.
4. Send it on, with the original times, when one of these happens:
   - the finger lifts;
   - a second finger touches;
   - the finger moves *along* the edge by more than the touch slop, as when someone drags a scrollbar;
   - the long-press timeout passes.

**The cost:** a tap at the edge arrives only when the finger lifts, and a slow inward swipe is still passed on after
the timeout.

If a control must react at once, `View.setSystemGestureExclusionRects` takes an area out of the Back gesture. Android
limits how much of each edge an app may exclude.

## How to check

Log the touch events and swipe back slowly. `ACTION_DOWN` and some `ACTION_MOVE` events are followed by
`ACTION_CANCEL`.

## Tested on

- Chrome for Linux in xp, full screen, reported on 25 November 2026.
- The order of events comes from Android's design and wasn't logged on this tablet.
- Lenovo's Back zone may be wider than the 75 pixels it reports. That wasn't checked.

**Also searched as:** edge swipe · scrollbar jumps
