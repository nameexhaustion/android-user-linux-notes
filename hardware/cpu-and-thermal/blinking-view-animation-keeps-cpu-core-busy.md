---
devices: [TB336FU]
component: Android views, infinite ObjectAnimator
status: workaround-tested
---

# A few blinking dots keep a CPU core busy and make an Android app stutter

▤ Lenovo TB336FU · Android 15 (ZUI 17) · MediaTek MT6835 · Mali-G57

- **Symptom:** a page with small pulsing status dots uses most of a CPU core and stutters, although nothing else on it
  changes.
- **Cause:** each dot had its own endless `ObjectAnimator`. While one runs, the UI thread goes through the views and draws
  again at every screen refresh, for as long as the dot is there.
- **Fix:** in the app: change all the dots from one timer, 10 times a second, and stop it when nobody can see them.

## What to do

1. Keep a list of the views that pulse. One `Handler` callback sets the alpha of all of them and posts itself again
   100 ms later.
2. Work out the alpha from `SystemClock.uptimeMillis()`, not from a step counter. The dots then stay in step, and a view that
   is rebuilt carries on where the old one was.
3. Stop the timer when the list is empty or the activity is paused. Take a view off the list in
   `onViewDetachedFromWindow`, or a removed dot keeps the timer running.
4. Hold the dots still while a finger is down or the page scrolls.

This suits a slow, soft pulse. A moving or turning icon would look jerky at 10 steps a second.

## How to check

Leave the page alone for 30 seconds and compare the frame count before and after:

```sh
adb shell dumpsys gfxinfo <package> | grep "Total frames rendered"
```

A page at rest should add almost none. With this fault the count rises all the time.

## Details

The page listed 15 devices, and 6 at a time showed a pulsing dot while the app tried to reconnect. CPU use is in percent of one
core, over 40 seconds, in three runs each:

| | CPU | Frames, about |
|---|---|---:|
| An animator per dot | 82.8, 83.1, 83.4% | 4,170 |
| One 10 Hz timer | 13.2, 13.2, 15.7% | not recorded |
| The timer, also held during touch, with fewer layout passes | 12.4, 12.8, 12.9% | 500 |

The rest of the load includes the reconnecting itself. With nothing connecting, the finished page used about 0.2% and drew no
frames in 30 seconds.

The same page also had single very slow frames, from
[rows that were measured many times](nested-linearlayout-measures-rows-many-times.md).

## Tested on

- xp's settings on the TB336FU, on 2 December 2026. No other device was measured.
- Animations that Android runs outside the UI thread, such as `AnimatedVectorDrawable`, weren't tried.

**Also searched as:** ValueAnimator.INFINITE · setRepeatCount · jank · high CPU · battery drain
