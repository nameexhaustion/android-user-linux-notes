---
devices: [TB522FU]
component: Android VelocityTracker, apps that clamp a forwarded finger position
status: reproduced
---

# A swipe flings backwards when an app holds the finger's position at the edge of the screen

▤ Lenovo TB522FU · Android 17 · mouse-source two-finger swipe

- **Symptom:** in an app that forwards touchpad scrolling to another device, swiping down repeatedly to scroll
  up moves the page a little, then it jumps back down by more. It was worse with the pointer near the bottom of the remote view.
- **Cause:** when a fast swipe is followed by identical positions, Android's `VelocityTracker` can report the
  **opposite** direction. This is measured. That the app's clamping of the position to the frame made those
  identical positions, and so the jump, is inferred: the swipe that jumped wasn't traced.
- **Fix:** in the app: use the clamped position only to choose the target, and take scroll distance and speed from
  the unclamped travel. At release, drop a fling that opposes the last step.
  - **Workarounds for users:** keep the pointer away from the edge of the remote view (not tried).

## What to do

- **Keep the travel when you clamp.** Send how far the finger went past the edge along with the clamped point.
  This passed tests on a computer, not on a device.
- **Check the direction at release.** On each axis, keep Android's velocity only if the last step that wasn't zero
  points the same way and ended within 45 ms of the release.

A tiny last twitch can still cancel a fling that was wanted, or let a backward one through.

## How to check

Build a swipe with `MotionEvent`: mouse source, two-finger swipe classification, one finger. From `DOWN`, move it
4 px/ms for 64 ms with a sample every 8 ms, then hold it still. Call `computeCurrentVelocity(1000)` before `UP`.

## Details

The finger moved up from Y = 500 px, so a negative velocity is the true direction. The values are the Y velocity
in px/s at the last `MOVE`.

| Time held still | 0 ms | 16 ms | 24 ms | 32 ms | 40 ms |
|---|---:|---:|---:|---:|---:|
| `VelocityTracker` | −4000 | −1085 | **+450** | **+1463** | **+1784** |
| With the check at release | −4000 | −1085 | 0 | 0 | 0 |

Separate `MOVE` events and one batch with history gave the same numbers.

## Tested on

- TB522FU, API 37, 29 December 2026, a small program outside any app, once per delivery mode. The check at
  release was probed with the same swipe mirrored.
- The jump was seen in xp's remote screen, scrolling ChatGPT under Xwayland from an Honor YLE-W09 touchpad to
  the TB522FU. Firefox on the same remote screen, and ChatGPT used locally, scrolled normally. Why the bottom was
  worse isn't known.
- The live gesture wasn't repeated with either change.

## See also

[A swipe sent to another program or device scrolls unevenly or stops without a
fling](forwarded-swipe-scrolls-unevenly-or-does-not-fling.md), which is about timing.

**Also searched as:** reversed velocity · scroll jumps back · remote desktop
