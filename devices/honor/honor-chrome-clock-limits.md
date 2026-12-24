---
devices: [LDY-AN00]
component: Honor and MediaTek power service
status: observed
---

# Chrome in a Linux environment gets lower CPU clocks than Android's Chrome on the Honor LDY-AN00

📱 Honor LDY-AN00 · Android 17 (MagicOS 11) · MediaTek MT6993 · Mali-G1-Ultra

- **Symptom:** the same page scrolls less smoothly in Linux Chrome than in Android's Chrome. About
  14% of frames come late, against 1.3%.
- **Cause:** unknown. The phone's power service limits the CPU clocks while the Linux app scrolls and
  leaves Android's Chrome unlimited, but nobody has shown that this makes the frames late.
- **Fix:** in the app: if it opens an Android performance hint session,
  [closing it](honor-ldy-an00-adpf-hints-move-threads-to-slower-cores.md) lowered the share of late frames to 12%.
  None is known for the clock limits.

## How to check

Record a [Perfetto](https://perfetto.dev/docs/) trace while you scroll the same page in both browsers,
and compare the counters `powerhal_c0_max`, `powerhal_c4_max` and `powerhal_c7_max`. A value of −1
means that the power service sets no limit. Use the `cpu_frequency_limits` trace event for the
limits themselves, because the shell can't read `scaling_max_freq` on this phone.

## Details

| While scrolling | Linux Chrome | Android's Chrome |
|---|---:|---:|
| Highest clock seen, CPU groups 0 / 4 / 7 | 1.8 / 2.6 / 2.6 GHz | 2.7 / 3.5 / 3.05 GHz |
| Limit set by the power service, groups 0 / 4 / 7 | 1.8–2.3 / 2.4–2.9 / 2.45–3.2 GHz | none |
| MediaTek `touch_boost` entries in the log | 1 | 94 |
| Frames shown per second | 102 | 117 |
| Intervals longer than 1.5 refresh periods | 13.7–14.0% | 1.3% |
| Dropped frames | 94 (1.8%) | 0 |
| CPU cores busy, of 8 | 3.3 | 2.6 |

**What the limits may explain.** The log shows Honor's service putting the Linux app into a mode
called `UX_SCROLLING_NORMAL_MODE`. The traces can't tell whether it does so because of the app's
identity, the way input reaches it or something else. The counters also cover only this service, so
other limits may exist.

**Why they may not explain the late frames.** The average clocks were similar in both runs and the
CPU wasn't fully used. Timing is another candidate: 4–6% of the frames handed to Android's
compositor less than 4 ms before their deadline were dropped, against under 1% of the earlier ones,
and Android's Chrome delivered its frames a steady 11 ms ahead. In a later test, the limits stayed
the same whether a performance hint session was open or closed, although the share of late frames
changed.

## Tested on

- 📱 Honor Magic8 Pro Air (LDY-AN00), MagicOS 11 on Android 17, 120 Hz, thermal status 0. The page
  was Ars Technica, scrolled by hand for 60 seconds, once in each browser.
- Linux Chrome ran in xp. Whether xp's performance hint session was active in that run wasn't
  recorded. The comparison of hints on and off is a separate test from the next day.

**Also searched as:** CPU frequency · power HAL · powerhal · janky scrolling
