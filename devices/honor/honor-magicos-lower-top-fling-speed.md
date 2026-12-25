---
devices: [YLE-W09]
component: MagicOS ViewConfiguration.getScaledMaximumFlingVelocity
status: observed
---

# The fastest flick scrolls less far on Honor's MagicOS: its top fling speed is 6000 dp/s instead of 8000

▤ Honor YLE-W09 · Android 17 (MagicOS 11)

- **Symptom:** a very fast flick through a list travels up to about 40% less far than Android's own numbers predict. Slower
  flicks travel as far as in Android's source. This is calculated from the measured limit, not seen in an app.
- **Cause:** MagicOS cuts the highest speed an app takes from a flick to 75%. `getScaledMaximumFlingVelocity()` multiplies
  Android's 8000 dp per second by the system property `sys.aps.maxFlingVelocity`, which is 75 here.
- **Fix:** none needed in most apps. In an app that computes its own glide: ask for the limit instead of assuming 8000, or
  measure the finger with a `VelocityTracker` and a limit of your own (not tried).

## How to check

```sh
adb shell getprop sys.aps.maxFlingVelocity    # 75 here; empty means Android's own limit
```

MagicOS uses values from 1 to 100 as a percentage and ignores others.

| | Android | This tablet |
|---|---:|---:|
| Highest speed of a flick | 8000 dp/s | 6000 dp/s |
| In pixels, at 2.5 pixels per dp | 20000 px/s | 15000 px/s |
| Distance of a glide at that speed | 17966 px | about 10900 px |
| Its time | 2.6 s | 2.1 s |

## Otherwise the glide is Android's

Honor's system has a scrolling curve of its own, called "smart slide", in the class `HwSmartSlideOptimizeImpl`. **It is
switched off here:** it needs the property `uifirst_listview_optimization_enable`, which isn't set. So `OverScroller` and
`Scroller` glide as in Android's source, and there is nothing to correct for.

![Two charts of the distance a list glides over time. After a slow flick, Android's curve ends at 146 pixels in 0.3 seconds and Honor's at 446 in 1.9. After a fast one, Android's ends at 5392 pixels in 1.5 seconds and Honor's at 3571 in 3.](assets/fling-curves.svg)

*Drawn from the two formulas. They agree to a pixel with what the tablet's own classes returned: Android's in distance and
time, Honor's also at ten points on the way.*

| Flick, pixels per second | `OverScroller` here | `Scroller` here | Honor's curve, if it were on |
|---:|---:|---:|---:|
| 1250 | 145 px, 333 ms | 146 px, 333 ms | 446 px, 1910 ms |
| 2500 | 485 px, 555 ms | 486 px, 555 ms | 893 px, 2276 ms |
| 5000 | 1618 px, 924 ms | 1618 px, 924 ms | 1786 px, 2642 ms |
| 10000 | 5392 px, 1540 ms | 5392 px, 1540 ms | 3571 px, 3008 ms |

If a device has it on, slow flicks go farther than in Android, fast ones less far, and all take longer. An app that wants the
same glide everywhere can use `Scroller`, which never uses Honor's curve.

The ends of lists do differ: Honor's own spring (`HwSpringBackHelperImpl`) pulls a list back there.

## Tested on

- ▤ Honor YLE-W09, 2.5 pixels per dp. The curves and the limit were measured on MagicOS 11.0.0.108 on 24 December 2026, by running the
  tablet's own classes in a small program. The property was still 75 on 11.0.0.118 a day later.
- The switch for Honor's curve was off for the system, Settings, the system UI, the launcher and xp. The launcher and the system
  UI also have scrolling code of their own, which wasn't read.
- The distance and time at 6000 dp/s are calculated with Android's formula, which gives the measured values at the other speeds. No
  app's scrolling was recorded.
- The property isn't set on a Lenovo TB522FU, a Lenovo TB336FU or an OPPO CPH2343. The Honor LDY-AN00 wasn't checked.

## See also

- [Flicking again and again doesn't scroll faster in an app](../../android/windows-and-input/repeated-flicks-do-not-speed-up-scrolling.md)

**Also searched as:** momentum scrolling · inertia · scroll distance · maximum fling velocity · HwRecyclerView · scroll friction
