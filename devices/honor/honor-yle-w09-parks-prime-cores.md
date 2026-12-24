---
devices: [YLE-W09]
component: MagicOS CPU power policy
status: workaround-tested
---

# Benchmarks and builds run at about half speed because the Honor MagicPad 4 parks its prime cores

▤ Honor YLE-W09 · Android 16 (MagicOS 10) · Snapdragon 8 Gen 5 · Adreno 829

- **Symptom:** a long job that uses every core reaches only 50–60% of the expected speed while
  nobody touches the tablet, and speeds up for a few seconds after a touch.
- **Cause:** MagicOS parks the two fastest cores (the prime cores, CPUs 6 and 7) and lowers the
  clock limits of the other six. Input lifts both limits for about three seconds. Load alone
  doesn't.
- **Fix:** in a helper that runs as Android's shell user: in Balanced mode, send a tap to a display that
  doesn't exist every two seconds, but [not during touches](#tap-only-when-nothing-is-pressed). In
  Performance mode this does nothing.
  - **Workarounds for users:** run the loop below from `adb shell`.

## What to do

**If you develop an app,** build the helper described under
[Tap only when nothing is pressed](#tap-only-when-nothing-is-pressed).

**If you use the tablet:**

1. Choose **Balanced** as the power mode, not Performance. `adb shell settings get system
   SmartModeStatus` prints `1` for Balanced.
2. Open `adb shell` and start this loop. Stop it with Ctrl+C.

   ```sh
   while :; do cmd input -d 1481637890 tap 0 0; sleep 2; done
   ```

   The number is a display ID that doesn't exist, so no window receives the tap.
3. Stop the loop before you use the tablet. The tap cuts short a finger or mouse button you are
   holding down, so drags and long presses break off. To leave it running, hold the tap back
   [during touches](#tap-only-when-nothing-is-pressed).

**What it needs:** the commands run as Android's shell user, which adb gives you. An ordinary app
can't send this input by itself. The loop ends when adb does, so turning off Wireless debugging stops
it even if you started it in the background.

**What else it changes:** the tap doesn't count as user activity, so the screen still turns off on
time. It does wake the tablet every two seconds and lets it run faster, which costs power and heat;
neither was measured.

**Balanced or Performance?** For work that uses all cores, choose Balanced with the tap: it has eight
cores available, and Performance usually has six. Performance raises the clock limits only for a
press that a window receives. Repeating such a press also keeps the screen on.

**When the tablet is warm, the tap may not help.** In a test under heavy load, input lifted nothing with
the skin sensor at 40.5–42.8 °C, far below critical heat. From about 43 °C it worked again, and from about 45 °C
it didn't. See [the CPU near its lowest clocks at 41–43 °C](honor-yle-w09-near-lowest-clocks-at-non-critical-heat.md).

## Tap only when nothing is pressed

The simple loop breaks off drags and long presses. xp avoids that in its "Fast cores" option: a helper
running as the shell user checks for touches before each tap and skips the tap if it finds one. The touch itself already wakes the cores.

To build the same, read the events in `/dev/input/event*`, which the shell user may do (`getevent` reads
the same files), and follow these rules:

| When | Tap? |
|---|---|
| A finger or pen is on the screen or trackpad, or a mouse or pen button is down | No |
| Less than one second since a mouse wheel step | No |
| The screen is off | No; start again when it comes on |
| A pen only hovers, or a keyboard or gamepad key is down | Yes. A key held for long would otherwise stop the taps |
| Something looks pressed, but its device has sent nothing for 60 seconds | Yes. The "lifted" event may have been lost |

- **Lost lifts happen.** The Honor Smart Touch trackpad kept reporting a touch with no finger on it.
  Without the 60-second rule, the taps would have stopped until someone touched it again.
- **Check last.** A touch that starts between the check and the tap is still cut short. Starting the
  `cmd` program takes about 15 ms. xp's helper sends the same command straight to Android's input
  service (`IBinder.shellCommand`), which cuts that gap to about 1.5 ms and wakes the cores just as well.
- **Count fingers by slot.** Some touchscreens never send `BTN_TOUCH`. Follow `ABS_MT_SLOT` and `ABS_MT_TRACKING_ID`
  instead, where −1 means lifted. After `SYN_DROPPED`, forget what you know and go on after the next `SYN_REPORT`.
  This was built and not tested.
- **Watch for new devices.** Look for new files in `/dev/input` before each tap, so that a mouse
  connected later counts too.
- **Injected touches don't show up there.** Remote-control software that injects its own touches has to
  report them to the helper separately.
- **Long holds.** No tap is sent during a hold, so the cores may be parked again if it lasts longer than
  about three seconds. This wasn't measured.

## How to check

Run a load on all cores, leave the tablet alone for five seconds, and read these from `adb shell`:

```sh
cat /sys/devices/system/cpu/cpu6/core_ctl/max_cpus       # 0: both prime cores parked, 2: both allowed
cat /sys/devices/system/cpu/cpu*/cpufreq/scaling_max_freq # the current clock limits, in kHz
```

Then touch the screen and read them again within two seconds. With this fault, `max_cpus` goes from 0
to 2 and the limits rise.

Don't rely on `scaling_cur_freq`: it can show 3.8 GHz for a parked core. To see whether CPUs 6 and 7
do any work, compare their busy time in `/proc/stat` before and after.

## Details

**What each power mode does.** The first number of each limit is for CPUs 0–5, the second for
CPUs 6–7.

| Mode (`SmartModeStatus`) | Prime cores after input | Clock limits without input | What lifts the limits |
|---|---|---|---|
| Balanced (1) | both, within about 0.2 s; parked again about 3 s after the last input | 2.48 / 2.23 GHz | touch, mouse, keys, the `input` command |
| Power saving (4) | both | 2.27 GHz / not recorded | input, as in Balanced; the repeated tap wasn't tested |
| Performance (5) | none, even while the limits are lifted | 2.48 / 2.23 GHz | a touch or mouse press that a window receives; not keys |

The Performance row isn't stable. On 25 October both prime cores were available and the clocks
unlimited. On 26 October the limit sat at 1.15 GHz about 60% of the time. The row shows 15 November,
at Honor's thermal level 1.

**Load alone changes nothing.** In Balanced mode without input, eight busy threads ran on about six
cores at up to 2.48 GHz.

**How well the tap works.** In Balanced, one tap every two seconds kept both prime cores available for
180 seconds with no other input.

**Input that doesn't count.** In any of these cases the prime cores stay parked and the limits stay
down:

- A tap that a program injects through Android's `injectInputEvent`, even as the shell user. Only the
  `input` command worked.
- In Performance mode: taps, swipes, holds and keys sent to a display that doesn't exist; a tap
  outside every window, although it counts as user activity; moving or scrolling the mouse; and
  contacts from a virtual touchscreen that fall outside its range.

**Performance mode in detail.** A press that a window received raised the limits to 3.32 and 3.80 GHz
within 0.4 s, and they fell back after about 2.3 s. Holding the press for ten seconds raised them for
only about 2.4 s. A press on a window of a private virtual display worked too, but it took the
keyboard focus away from the tablet's screen until the next touch. None of these brought back the
prime cores.

**Allowed isn't the same as running.** `core_ctl/max_cpus` is a ceiling, and idle cores below it can
still be paused. In one reading all eight cores were allowed, but CPU 2 and CPU 7 were paused. A
moment later CPUs 0–5 were all active again. The
`Paused` lines in `core_ctl/global_state` show which ones.

**Pinning doesn't get around it.** Programs in the tested Linux environment could ask for CPUs 6 and
7 with `taskset`, and the call succeeded, but the work still ran on another core.

**An app can't limit its own threads either.** `sched_setattr` with a utilisation clamp (`uclamp.max`) fails with
`EPERM`, even for the calling thread and for the value 1024, which limits nothing. Seen on 12 November 2026.

## Tested on

- ▤ Honor MagicPad 4 (YLE-W09), MagicOS on Android 16, from 22 October to 15 November 2026. The
  reading of paused cores is from 5 December. Other Honor devices weren't tested for parking.
- The thermal level wasn't recorded for the October measurements, including the table's Balanced and
  Power saving rows.
- "Balanced beats Performance" follows from the number of cores available. The two weren't compared
  with a benchmark.
- The tap was tested at a fixed two-second rate by xp's own helper, which runs the same command. The
  loop above is a shorter form of it.
- The touch check followed real touches on the screen and the trackpad. Mouse buttons and wheel steps were
  first tested with simulated events. In later use, mouse drags made through a remote viewer on the
  built-in screen weren't cut short while the helper ran. No such record exists for finger drags.
- On 📱 Honor LDY-AN00, a MediaTek phone, the same tap didn't improve scrolling.

**Also searched as:** CPU frequency · core parking · slow benchmark · Geekbench
