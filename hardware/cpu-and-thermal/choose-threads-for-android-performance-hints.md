---
devices: [LDY-AN00]
component: Android performance hints (ADPF)
status: timing-tested
---

# Choose which threads to put in an Android performance hint session (ADPF)

📱 Honor LDY-AN00 · Android 16 (MagicOS 10) · MediaTek MT6993 · Mali-G1-Ultra

- **Symptom:** an app that hosts another program, such as a browser, a game engine or an emulator, doesn't know
  which of its many threads draw the frames. A session with the wrong threads helps less.
- **Cause:** threads that decode images are busy too, but in long runs. The threads that make frames work in many
  short bursts.
- **Fix:** in the app: measure each thread's bursts and add the ones that are busy but brief.

## What to do

1. While the app draws, read `/proc/<pid>/task/<tid>/schedstat` for each thread every 250 ms. The first number is
   the time it ran, in nanoseconds. The third is how many times it ran.
2. Add a thread if it ran for at least 10% of the time, in bursts of 1 ms or less on average.
3. Keep it until it has been quiet for 10 seconds.
4. Use at most 8 threads, the busiest first.
5. Change the list with `APerformanceHint_setThreads()` (Android 14 and later). On older versions, close the session and
   create a new one.

- **Threads of your app's other processes are allowed** if they have the same user id.
- **Use one session.** A second one for audio cancelled the gain in our test.
- **Watch the cost.** Reading every thread each time is slow. Skipping quiet ones cut our cost from 277 to 14 ms in a
  test run.

**Measure on each device and Android version.** On the same phone, Android 17 made the session
[harmful](../../devices/honor/honor-ldy-an00-adpf-hints-move-threads-to-slower-cores.md).

## Details

Skipped refreshes while scrolling in Chrome for Linux:

| Page | No session | 10% rule only | 10% and short bursts |
|---|---|---|---|
| normal page | 7.6 to 9.4% | | 2.8 to 3.9% |
| many images | 10.1 to 13.7% | 9.9 to 10.5% | 9.2 to 9.6% |

Image decoders ran for 4 ms at a time on average and up to 110 ms. Frame threads ran for 0.2 to 0.7 ms.

## Tested on

- 📱 Honor LDY-AN00, Android 16, 30 October 2026.

## References

- [Android Dynamic Performance Framework](https://developer.android.com/games/optimize/adpf)
- [APerformanceHint_setThreads](https://developer.android.com/ndk/reference/group/a-performance-hint)

**Also searched as:** PerformanceHintManager · frame drops
