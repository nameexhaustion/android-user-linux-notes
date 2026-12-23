[Field guide](../../README.md) / [Hardware](../README.md)

# CPU speed, heat and battery

Why a device is slower than it should be, and why its readings mislead.

| Symptom | Devices | Fix |
|---|---|---|
| [The CPU runs at half speed while Android reports thermal status 0](cpu-limits-while-thermal-status-none.md) | TB522FU | None known to lift the limits. In a monitoring app: read the real limits |
| [A battery monitor shows negative watts while charging, or 0 W](battery-power-negative-or-zero-watts.md) | TB522FU, PKM110, LDY-AN00, YLE-W09 | In the app: check the sign and the unit |
| [Which threads to put in a performance hint session (ADPF)](choose-threads-for-android-performance-hints.md) | LDY-AN00 | In the app: those that are busy in short bursts, at most 8 |
| [A few blinking dots keep a CPU core busy and make an app stutter](blinking-view-animation-keeps-cpu-core-busy.md) | TB336FU | In the app: change all of them from one 10 Hz timer, and stop it off screen |
| [Opening or updating a short list takes a third of a second (nested `LinearLayout`s)](nested-linearlayout-measures-rows-many-times.md) | TB336FU | In the app: `setBaselineAligned(false)`, and an exact size for the root |
| [Scrolling a page of custom-drawn charts uses most of a CPU core](scrolling-custom-drawn-charts-uses-most-of-a-cpu-core.md) | LDY-AN00 | Partial. In the app: a hardware layer for each chart view |
| [A build keeps the CPU cores the app had when it started](build-keeps-cores-it-started-with-cpuset.md) | CPH2343 | In the app: start long jobs while on the screen (slow case not tested) |
| [A temperature monitor warns too early, too late or not at all](thermal-thresholds-differ-dumpsys-formats.md) | TB522FU, YLE-W09, LDY-AN00, CPH2343, SM-S731B | In the app: read the device's own limits |

Seen on one maker's devices only:

- Honor: [parked prime cores](../../devices/honor/honor-yle-w09-parks-prime-cores.md),
  [a CPU held near its lowest clocks at 41–43 °C](../../devices/honor/honor-yle-w09-near-lowest-clocks-at-non-critical-heat.md) and
  [lower clocks for Chrome in a Linux environment](../../devices/honor/honor-chrome-clock-limits.md)
- Lenovo: [the launcher keeps one CPU core busy](../../devices/lenovo/lenovo-zui-launcher-uses-full-cpu-core-in-desk-mode.md)
- OPPO: [a long CPU-heavy program ends with "Killed"](../../devices/oppo/oppo-coloros-kills-cpu-heavy-work-when-warm.md)
