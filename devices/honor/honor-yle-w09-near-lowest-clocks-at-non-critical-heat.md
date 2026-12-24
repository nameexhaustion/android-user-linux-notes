---
devices: [YLE-W09]
component: MagicOS thermal control
status: reproduced
---

# Honor MagicPad 4 holds its CPU near its lowest clocks at 41–43 °C, well below critical heat

▤ Honor YLE-W09 · Android 16 (MagicOS 10) · Snapdragon 8 Gen 5 · Adreno 829

- **Symptom:** during a long job on a warm tablet, the CPU is limited to 806 MHz on six cores and 1,017 MHz on the two
  fast ones, about a quarter of full speed. It stays there, even while you use the tablet.
- **Cause:** on this tablet, the CPU can become stuck in a low performance state in a range of non-critical temperatures
  (40.5–42.8 °C on the skin sensor in the test). Taps that would normally boost the CPU have no effect there. Below this
  range, and just above it (about 43–45 °C), the CPU boosts normally in response to taps.
- **Fix:** none known.
  - **Workarounds for users:** leave the range in either direction.
    - **Cool the tablet** to below about 38 °C: use less load, remove the case or add a fan.
    - **Or warm it up** to about 43–44 °C, for example with a load on the GPU. Taps then boost the CPU again. From about 45
      °C they stop working once more, and the limits are lower still.
      Don't do this with an external monitor connected: the heat can overshoot and turn it off.

| Skin sensor | Android calls it | Limits, CPUs 0–5 / 6–7 | Honor's level |
|---|---|---|---|
| Below about 38 °C | Light, or no heat | 1,152 / 1,497 MHz | 1 |
| **40.5–42.8 °C in the test** | **Moderate** | **806 / 1,017 MHz** | **2** |
| From about 43 °C | Severe | 806 / 1,017 MHz, full speed after a touch | 3 |
| From about 45 °C | Severe | 691 / 806 MHz, the lowest seen | 4 |

Full speed is up to 3.32 and 3.80 GHz. All four rows are below Android's critical level.

## Honor's heat levels

MagicOS keeps a heat level of its own, separate from Android's, and the CPU limits follow it. You can read it as the
system setting `ThermalTempLevel`. Android's own status therefore doesn't tell you when the CPU is held back.

## What to do

- **Cooling is the lasting way out.** Once the limits are down, a degree or two isn't enough: they started to rise again at
  37.8 °C.
- **Warming up works at once, but the window is narrow.** In the test, a GPU load took the skin sensor to 43.11 °C, and the
  next touch brought full speed. Each burst adds heat, and the sensor can keep rising for
  8 to 14 seconds after the limits return: it reached 48.1 °C or more four times. So watch it, and unplug a monitor first. From about 45 °C the CPU drops to its lowest limits
  until it is back at 44 °C, and at 48 °C Android
  [turns off an external monitor](../../hardware/displays/monitor-stays-off-after-heat.md).
- **If you use [repeated taps to keep the fast cores awake](honor-yle-w09-parks-prime-cores.md),** check Honor's level
  when they seem to have stopped working. The presses in this test were real ones. The repeated tap uses the same boost,
  but wasn't tested at level 2.

**These don't help:** the clock limits can't be written from adb, and
`cmd power set-fixed-performance-mode-enabled`, `cmd power set-mode 1` and
`cmd thermalservice override-status` had no effect on them.

## How to check

```sh
adb shell settings get system ThermalTempLevel
adb shell 'cat /sys/devices/system/cpu/cpufreq/policy[06]/scaling_max_freq'
adb shell 'for z in /sys/class/thermal/thermal_zone*; do [ "$(cat $z/type)" = shell_front ] && cat $z/temp; done'
```

The first command prints Honor's level, the second the current limits in kHz, and the third the front skin sensor, which
updates about every five seconds. Touch the screen and run the second command again within two seconds. At level 2 the
numbers don't change.

If the limits are around 2.2–2.5 GHz and rise when you touch the screen, the cause is
[parked prime cores](honor-yle-w09-parks-prime-cores.md), not heat.

## Details

**Taps in the test:** none of 27 presses raised the limits at level 2. At level 3, full speed lasted until 2–3 seconds after
the last input, or until the CPU reached about 105 °C. Below the range, the boost was seen on a cooler tablet, not under
this load.

**The missing boost comes from the level,** not from a limit on how often input helps. For about eight minutes at level 2, touches, mouse buttons, the
wheel, mouse movement and keys had no effect. Then a load on the GPU warmed the tablet to 43.11 °C and level 3. The
first touch after that worked at once.

**The levels change at different temperatures on the way up and down:**

| Change | Skin sensor |
|---|---|
| Up, level 2 to 3 | 43.11 °C |
| Up, level 3 to 4 | 45.04 °C once, estimated 45–45.3 °C |
| Down, level 4 to 3 | 43.67–43.99 °C in all 17 cases |
| Down, level 3 to 2 | 40.99 °C |
| Down, level 2 to 1 | 37.78 °C |

Where level 1 becomes level 2 on the way up wasn't seen. So the range with these
limits probably starts below the 40.5 °C that were tested.

**Android's own levels** are 37 °C (light), 40 °C (moderate), 43 °C (severe), 48 °C (critical) and 52 °C (emergency).

The kernel's own cooling devices stayed at 0, so the limits come from a service above the kernel. Honor's PowerGenie is
the likely one, which isn't proven.

## Tested on

- ▤ Honor YLE-W09, MagicOS on Android 16, Balanced mode, 13 November 2026, with an all-core load and a USB-C monitor.
- The limits for each level aren't fixed: on 4 November, level 4 allowed 1.65 GHz on both clusters.
- "Lowest" means the lowest limits seen in these tests, not the lowest clocks the chip supports.

**Also searched as:** touch boost · input boost · tap has no effect · throttling · overheating · slow when warm
