---
component: Android Scroller and OverScroller, as apps use them
status: observed
---

# Flicking again and again doesn't scroll faster in an app, although it does in Chrome

Any Android version

- **Symptom:** in Chrome, several quick flicks in a row scroll a long page faster and faster. In your app each flick starts from
  scratch, so a long list or scrollback never moves faster than a single flick can make it.
- **Cause:** the app stops the glide when the finger touches the screen, and its speed is lost. `Scroller` and `OverScroller` add
  up speeds only if the old glide is still running when `fling()` is called.
- **Fix:** in the app: remember the speed the glide **started** with, and add it to the next flick if that follows quickly in the
  same direction. Built, not tried on a device.

## What to do

These are the rules of Chrome's `FlingBooster`, as xp applies them to vertical scrolling. Speeds are in dp per second.

| When | Rule |
|---|---|
| Finger down | Note the glide's starting speed and its present speed. xp stops the glide here; Chrome waits for the scroll |
| Finger down until the scroll begins | At most 50 ms |
| Between two moves, and from the last move to the lift | At most 50 ms |
| Each move | In the glide's direction and, after the first, at 150 or faster |
| The lift | The old glide was still at 350 or faster when the finger came down, and the new flick is too |

If all of them hold, start the new glide at **the new flick's speed plus the old glide's starting speed**. Otherwise use the
flick's speed alone. The starting speed includes what earlier flicks added: three flicks at 4000 give glides at 4000, 8000
and 12000.

- **Drop the noted speed** when something else ends the glide: a tap, a second finger, the wheel, a key or a resize.
- **Set a limit of your own.** Chrome's class has none, but `Scroller` keeps the distance in an `int`. By its formula, that
  overflows somewhere above 10 million pixels per second. xp stops at 1 million.
- **Skip positions that Android predicted.** To match the screen's refresh, Android may report a finger slightly ahead of where it is.
  The next real position can then lie behind it and look like a change of direction. From Android 15 on, such a position is marked
  (`PointerCoords.isResampled()`). This was found by reasoning, not seen on a device.
- **Read the finger in coordinates that don't move** with the content.

## Why Android's own flywheel is weaker

`OverScroller` promises that "successive fling motions will keep on increasing scroll speed", and `Scroller` does the same by
default. Two things limit that:

- **Many views stop the glide first.** `ScrollView` and `RecyclerView` call `abortAnimation()` when a finger lands on a glide,
  so nothing is left to add. `ListView` lets the glide run on under the finger for as long as the finger keeps moving with it.
- **They add only the speed that is left** in the old glide, not the speed it started with.

One flick is limited too: views commonly cut it at `getScaledMaximumFlingVelocity()`, 8000 dp per second in Android and
[6000 on an Honor tablet](../../devices/honor/honor-magicos-lower-top-fling-speed.md).

## Tested on

- The gap to Android's Chrome was noticed by hand in xp's terminal. The device wasn't recorded.
- Chrome's rules, `Scroller`, `OverScroller`, `ListView`, `ScrollView` and `RecyclerView` were read in their main branches on
  25 December 2026. No speeds were measured in Chrome or in those views.
- xp's version of the rules passed tests on a computer. How it feels, and how often real flicks meet the 50 ms limits, wasn't
  checked on a device.

## References

- [Chromium's `fling_booster.cc`](https://chromium.googlesource.com/chromium/src/+/main/ui/events/blink/fling_booster.cc)
- [Android's `Scroller.java`](https://android.googlesource.com/platform/frameworks/base/+/refs/heads/main/core/java/android/widget/Scroller.java)
  and [`OverScroller.java`](https://android.googlesource.com/platform/frameworks/base/+/refs/heads/main/core/java/android/widget/OverScroller.java)
- [A flick scrolls much too far in a terminal built on Termux's view](termux-terminal-view-fling-scrolls-too-far.md)

**Also searched as:** fling boosting · momentum scrolling · inertia · fling velocity · scroll speed limit · successive flings
