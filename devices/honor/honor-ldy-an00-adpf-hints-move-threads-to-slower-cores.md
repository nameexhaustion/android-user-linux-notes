---
devices: [LDY-AN00]
component: Android performance hints (ADPF) on MagicOS 11
status: workaround-tested
---

# Android performance hints (ADPF) move an app's threads to slower cores and drop frames on the Honor LDY-AN00

📱 Honor LDY-AN00 · Android 17 (MagicOS 11) · MediaTek MT6993 · Mali-G1-Ultra

- **Symptom:** scrolling in Chrome for Linux gets less smooth when xp asks Android for help meeting frame
  deadlines. About 16.5% of frames came late with performance hints on and 12% with them off.
- **Cause:** with hints on, Chrome's Viz compositor and xp's compositor spent nearly all their CPU time on the
  slowest cores (CPUs 0–3). What makes the phone put them there is unknown.
- **Fix:** compare where the threads run with the hint session open and closed. Keep it closed if it repeatedly
  moves them to slower cores and more frames arrive late.
  - **Workarounds for users:** in xp, try **Settings → Display → Frame performance hints (ADPF) → Auto** first.
    If scrolling stays uneven, try **Off**. Auto leaves hints on when its check is inconclusive.

## How to check your app

1. **Repeat the same gesture on the same page** with the hint session open, closed and open again. Let the
   page finish loading first. While the session is open, check that Android's
   [performance hint API](https://developer.android.com/ndk/reference/group/a-performance-hint) accepts your
   reports of how long the work took. Seeing frames on screen isn't enough, because an app can draw occasional frames
   without sending a report.
2. **Check whether scrolling gets worse.** In a [Perfetto](https://perfetto.dev/docs/) trace, compare the
   share of frames that arrived late in each period. Count dropped frames too.
3. **Check where the threads ran.** For each [thread you're testing](../../hardware/cpu-and-thermal/choose-threads-for-android-performance-hints.md),
   compare the share of its running time on the slowest cores. To sample this in the app, read the last
   core used (field 39 of `/proc/<pid>/task/<tid>/stat`) and weight each sample by the thread's running time.

If threads spend more time on slow cores and more frames arrive late with hints on, repeat the test to see if the
effect holds. **If the threads stay on slow cores even with hints off,** the comparison may be inconclusive.
[Another session can hide the change](#how-another-hint-session-can-hide-the-change).

## How another hint session can hide the change

A session in another process can keep your threads on the slow cores while yours is closed, so closing yours
seems to make no difference. Run `adb shell dumpsys performance_hint` before and after closing your session,
and check which sessions and threads remain. If you can, repeat the test without the other sessions, even ones
that report no work.

In an experiment on Android 17, a helper running as Android's shell opened a hint session for **its own thread
only** and reported no work. Even while xp closed its own session, Chrome's Viz compositor and xp's compositor
each spent over 98% of their CPU time on the slowest cores.

With the helper's session open, xp's Auto check saw little change in where the threads ran and kept hints
on in both runs. Without that session, Auto turned hints off in both runs. Auto checks thread placement
only. Start a fresh app process to repeat the check.

In a separate test with xp's hints off, a shell helper that did report work for itself moved both compositors
to slower cores. Chrome's renderer has a compositor of its own, which stayed mostly on faster cores.
**Whether one ordinary app can affect another this way wasn't tested.**

## Why the workload needs to match

Compare periods that do the same work, or a change in the work can look like an effect of the hints. In xp's
first attempt, the period with the session open caught a page loading (51 frames per second, 46% of CPU time on
the slow cores) and the closed period caught scrolling (116 frames per second, 4%). Either the work or the hints
could explain that difference. On the second try the frame rates were similar throughout, and the threads moved
back to the slow cores when hints came back on:

| Session | Frames per second | Time on the slow cores |
|---|---:|---:|
| Open | 111 | 75% |
| Closed | 115 | 19% |
| Open again | 100 | 74% |

xp then kept the session closed, and 10.3% of the run's frames came late (527 of 5,123).

An earlier run ended with xp keeping the session open. Its first period wasn't recorded, so the reason is unknown.

## Which threads moved on Android 17?

The two compositors spent nearly all their time on the slowest cores with the session open. Chrome's renderer
main thread still spent most of its time on faster cores. The table gives each thread's share of running time
on CPUs 0–3, averaged over two pairs of runs.

| Thread | Session closed | Session open |
|---|---:|---:|
| xp's compositor | 15% | 98% |
| Chrome's Viz compositor | 16% | 96% |
| Chrome's GPU process, main thread | 14% | 85% |
| Chrome's renderer, main thread | 9% | 35% |

The threads that moved ran at a lower average clock. Viz also waited longer for a free core, a median of 82 µs
against 46 µs. xp's compositor also had less time to spare with the session open: it finished its frames a median
7.6 ms before their deadline, against 8.8 ms with it closed. Other threads sampled outside the session showed little
change in these runs.

The trace gave no explanation for the move. The minimum utilization clamp (`uclamp.min`) stayed at zero and
the power service's counters didn't change. The phone's [clock limits on Linux Chrome](honor-chrome-clock-limits.md)
are a separate problem.

**More frames came late in both pairs.** Each run was 60 seconds of scrolling by hand, without restarting
the app. Marking the session as a graphics pipeline didn't help either.

| Run | Session | Late frames (over 1.5 refresh periods) | Dropped frames |
|---|---|---:|---:|
| Pair 1 | closed | 434 / 3,664 (11.8%) | 15 |
| Pair 1 | open | 661 / 3,930 (16.8%) | 89 |
| Pair 2 | closed | 360 / 2,996 (12.0%) | 15 |
| Pair 2 | open | 856 / 5,296 (16.2%) | 121 |
| Extra | open, as a graphics pipeline | 852 / 5,079 (16.8%) | 86 |

Reporting actual work times instead of frame intervals, reporting three times the work and calling
`APerformanceHint_notifyWorkloadIncrease` didn't help either: the two compositors still ran almost entirely on the
slowest cores.

## Check again after a system update

On Android 16 the display session alone made scrolling smoother. Opening a second session for audio cancelled
the benefit. This test counted refreshes skipped as a Wikipedia article scrolled under four short swipes.
The first row covers five runs per setting and the last covers three.

| Android 16 test | Skipped, sessions closed | Skipped, sessions open |
|---|---:|---:|
| Display session | 7.6–9.4% | 2.8–3.9% |
| Display session, separate runs | 7.8–9.3% | 4.2–5.8% |
| Display and audio sessions | 6.9–11.5% | 9.2–10.9% |

The tests on the two Android versions used different pages, gestures and measures. They can't tell us whether
the update alone caused the change.

## Tested on

- 📱 Honor Magic8 Pro Air (LDY-AN00), 120 Hz. Android 16 on 30 October 2026 and Android 17 (MagicOS 11)
  on 11 December 2026. The Android 17 comparison used Chrome Stable for Linux on Ars Technica.
- The shell helper tests used Linux Chrome on Android 17 on 27 December 2026. The silent helper test
  used a diagnostic build that forced Auto in a fresh process each run.

**Also searched as:** PerformanceHintManager · APerformanceHint · cpuset · jank
