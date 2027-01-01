---
component: Apps that forward touches to another program or device
status: observed
---

# A swipe sent to another program or device scrolls unevenly or stops without a fling

Any device · Android's touch batching and velocity tracking

- **Symptom:** in a remote-control app, or an app that shows Linux windows, a quick swipe scrolls in jerks, flings at
  the wrong speed, or stops dead when the finger lifts.
- **Cause:** the other side measures speed from the time between touch points, and forwarding changes those times.
  Android also delivers touches in batches, one per frame.
- **Fix:** in the app: ask for touches without batching, and send each point's own time along. Not measured on a
  device.

## What to do

**On the device with the finger:**

1. Call `view.requestUnbufferedDispatch(event)` on `ACTION_DOWN`. Otherwise Android holds the points back until the
   next frame.
2. Send the historical points of each event too (`getHistoricalX`, `getHistoricalEventTime`).
3. On Android 15 and later, skip points for which `PointerCoords.isResampled()` is true. Android made them up for the
   frame.
4. With each point, send the time since the finger touched down.

**On the device that injects the touches:**

1. Note the local time of the injected `ACTION_DOWN`.
2. For every later event, set `eventTime` to that time plus the offset you received. Never go backwards, and never
   beyond the current time.

This needs no common clock and adds no delay.

## How to check

Log the time of the last few moves and of the release on both sides. A gap of more than 40 ms before the release,
which the finger didn't make, stops the fling. A real pause before lifting must still give no fling.

## Details

- **Batching:** by calculation, a point waits 8.5 ms on average at 144 Hz and 13 ms at 60 Hz.
- **Chrome for Linux** takes the time when it *reads* a touch, not the time in the Wayland event. Points that arrive
  together look like one jump.
- **Android's `VelocityTracker`** forgets the movement when more than 40 ms pass before the release. If the finger
  lifts 8 ms after the last move and the network adds 40 ms, the pause looks like 48 ms.

If the first touch itself arrives late, the following points are squeezed together. Only waiting before injecting
could repair that.

## Tested on

- A user saw flings fail now and then in xp's remote screen over a slow connection, December 2026. No trace ties a
  particular one to this cause.
- The changes were built, and tested only without a device. The causes come from reading Android's and Chromium's
  source.

## See also

[A swipe flings backwards when the forwarded position stops at the edge](swipe-flings-backwards-position-clamped-at-edge.md):
there the positions are at fault, not the times.

## References

- AOSP:
  [VelocityTracker.cpp](https://android.googlesource.com/platform/frameworks/native/+/refs/heads/main/libs/input/VelocityTracker.cpp)
- Android:
  [`requestUnbufferedDispatch`](https://developer.android.com/reference/android/view/View#requestUnbufferedDispatch(android.view.MotionEvent))

**Also searched as:** jerky scrolling · remote control
