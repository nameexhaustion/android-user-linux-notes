---
devices: [LDY-AN00]
component: Android performance hints (ADPF) on MagicOS 11
status: workaround-tested
---

# Android performance hints (ADPF) move an app's threads to slower cores and drop frames on the Honor LDY-AN00

📱 Honor LDY-AN00 · Android 17 (MagicOS 11) · MediaTek MT6993 · Mali-G1-Ultra

- **Symptom:** an app that opens a performance hint session scrolls less smoothly than without one. In
  Linux Chrome, about 16.5% of frames came late with the session and 12% without it.
- **Cause:** the phone runs every thread in the session on its slowest cores, CPUs 0–3. Which part of
  the system decides this is unknown. On Android 16, the same session made scrolling smoother.
- **Fix:** in the app: compare thread placement with the session open and closed, and close it if it
  moves the threads to the slow cores.
  - **Workarounds for users:** in xp, set **Settings → Display → Frame performance hints (ADPF)** to Auto, which makes
    this check, or to Off.

## What to do

These steps are for an app that uses Android's
[performance hint API](https://developer.android.com/ndk/reference/group/a-performance-hint).

1. During steady drawing, sample the core each session thread last ran on (field 39 of
   `/proc/<pid>/task/<tid>/stat`) and weight it by the thread's running time.
2. Do this for a few seconds with the session open, then closed, then open again. Discard the
   comparison if the frame rates of the periods differ by more than a factor of two.
3. If both open periods spend far more time on the slowest cores than the closed one, keep the session
   closed. xp's limit is 40 percentage points.
4. Check again after a system update. This phone went from better to worse with its Android 17 update.

**To choose the threads,** see [which threads to put in a session](../../hardware/cpu-and-thermal/choose-threads-for-android-performance-hints.md).

**Open only one session.** On Android 16 a second session, for audio threads, cancelled the benefit of
the first.

**These changes to the session didn't help:** marking it as a graphics pipeline, reporting real work
times instead of frame intervals, reporting three times the work, and calling
`APerformanceHint_notifyWorkloadIncrease`. Being in the session is enough to move a thread.

## How to check

`adb shell dumpsys performance_hint` lists the open sessions and their threads. Record a
[Perfetto](https://perfetto.dev/docs/) trace of the same scrolling with the session open and closed, and
compare how much time the session's threads spend on each core.

## Details

Each run was 60 seconds of scrolling by hand, in the order off, on, off, on, without restarting the app.
The shares are running time on CPUs 0–3, averaged over the two pairs.

| Thread | Session closed | Session open |
|---|---:|---:|
| xp's compositor | 15% | 98% |
| Chrome's Viz compositor | 16% | 96% |
| Chrome's GPU process, main thread | 14% | 85% |
| Chrome's renderer, main thread | 9% | 35% |

| Run | Session | Late frames (over 1.5 refresh periods) | Dropped frames |
|---|---|---:|---:|
| Pair 1 | closed | 434 / 3,664 (11.8%) | 15 |
| Pair 1 | open | 661 / 3,930 (16.8%) | 89 |
| Pair 2 | closed | 360 / 2,996 (12.0%) | 15 |
| Pair 2 | open | 856 / 5,296 (16.2%) | 121 |
| Extra | open, as a graphics pipeline | 852 / 5,079 (16.8%) | 86 |

**The slow cores also run slower.** The moved threads ran at a lower average clock, and the Viz
compositor's median wait for a free core rose from 46 to 82 µs. Threads outside the session stayed where
they were. With the session open, the compositor finished its frames a median 7.6 ms before their
deadline, against 8.8 ms with it closed. No setting visible in the trace explains the move: the minimum utilization clamp
(`uclamp.min`) stayed at zero and the power service's counters didn't change.

**The check in practice.** In a later run xp's own check compared three seconds of drawing with the
session open, closed and open again, sampling each thread's core every 250 ms. Its first attempt compared a loading page (51 frames per second,
46% on the slow cores) with scrolling (116 and 4%), so it was discarded. The second attempt matched:

| Session | Frames per second | Time on the slow cores |
|---|---:|---:|
| Open | 111 | 75% |
| Closed | 115 | 19% |
| Open again | 100 | 74% |

xp then kept the session closed, and 10.3% of the run's frames came late (527 of 5,123).

**Android 16 gave the opposite result.** The test there counted refreshes skipped while a Wikipedia
article scrolled under four short swipes. The first row is five runs with each
setting, the last row three.

| Android 16 test | Skipped, sessions closed | Skipped, sessions open |
|---|---:|---:|
| Display session | 7.6–9.4% | 2.8–3.9% |
| Display session, separate runs | 7.8–9.3% | 4.2–5.8% |
| Display and audio sessions | 6.9–11.5% | 9.2–10.9% |

## Tested on

- 📱 Honor Magic8 Pro Air (LDY-AN00), 120 Hz. Android 17 (MagicOS 11) on 11 December 2026, with Chrome
  Stable from a Linux environment on Ars Technica; Android 16 on 30 October 2026.
- The two Android versions were tested with different pages, input and measures, so the comparison
  doesn't prove that the update alone caused the change.
- The check looks only at thread placement. It doesn't measure whether frames arrive on time.
- One other run of the check kept the session open. Its first period wasn't recorded, so the reason is
  unknown.
- The clock limits this phone puts on Linux Chrome are
  [a separate problem](honor-chrome-clock-limits.md).

**Also searched as:** PerformanceHintManager · APerformanceHint · cpuset · jank
