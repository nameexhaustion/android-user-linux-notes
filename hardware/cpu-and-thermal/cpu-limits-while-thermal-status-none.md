---
devices: [TB522FU]
component: Qualcomm thermal-engine (thermal-engine-v2)
status: observed
---

# CPU runs at half speed while Android reports thermal status 0 (none) on a Snapdragon tablet

▤ Lenovo TB522FU · Android 17 (ZUXOS) · Snapdragon 8 Elite · Adreno 830

- **Symptom:** the CPU's clock limits drop to about half, but Android's thermal status is 0 (`NONE`)
  and monitoring apps report no throttling.
- **Cause:** Qualcomm's `thermal-engine-v2` limits the clocks through its own cooling devices.
  Android's thermal service doesn't include them.
- **Fix:** none known to lift the limits. In a monitoring app: read `scaling_max_freq` and the
  `cpu-cluster` cooling devices instead of the thermal status.

## How to check

```sh
adb shell 'for p in /sys/devices/system/cpu/cpufreq/policy*; do cat $p/scaling_max_freq $p/cpuinfo_max_freq; done'
adb shell 'for c in /sys/class/thermal/cooling_device*; do echo "$(cat $c/type) $(cat $c/cur_state)/$(cat $c/max_state)"; done'
adb shell dumpsys thermalservice
```

With this fault, `scaling_max_freq` (the current limit) is below `cpuinfo_max_freq` (the hardware's
maximum), and `cpu-cluster0` or `cpu-cluster1` has a state above 0, while `Thermal Status` is 0. Neither
frequency file is the clock at this moment.

In the output of `dumpsys thermalservice`, read the block `Current temperatures from HAL`. The block
`Cached temperatures` was out of date here.

## Details

| Cluster | Hardware maximum | Current limit | `cpu-cluster` state |
|---|---:|---:|---:|
| `policy0` | 3,532.8 MHz | 1,785.6 MHz | 8 of 15 |
| `policy6` | 4,320 MHz | 1,958.4 MHz | 11 of 15 |

The state is the number of steps down from the top of the cluster's frequency table, and in both clusters
it gives exactly the limit shown.

Android's status stayed at 0 because it follows a different sensor. The skin sensor read 40.3 °C, and its
first threshold on this tablet is 48 °C. The thermal service lists CPU cooling devices of its own,
`cpufreq-cpu0` and `cpufreq-cpu6`, and both read 0.

**A high reading alone isn't a limit.** On this tablet one power-chip zone, `pmih010x_lite_tz`, read 57 °C, but its first
trip point is 125 °C. The other power-chip zones start at 95 °C. A monitoring app that judges them like the battery
shows a false alarm. Compare each zone in `/sys/class/thermal` with its own `trip_point_*_temp`.

Android documents the [thermal status](https://developer.android.com/reference/android/os/PowerManager#THERMAL_STATUS_NONE),
and the Linux kernel the [frequency limits](https://docs.kernel.org/admin-guide/pm/cpufreq.html).

On an Honor tablet, limits below Android's critical temperature come from the maker's own service:
[Honor YLE-W09](../../devices/honor/honor-yle-w09-near-lowest-clocks-at-non-critical-heat.md).

## Tested on

- ▤ Lenovo TB522FU, ZUXOS on Android 17: one reading on 9 December 2026. The power-chip zones were read on
  7 December. The load and power mode weren't
  recorded, and no other Snapdragon device was checked.

**Also searched as:** CPU throttled · slow CPU · PMIC · `trip_point`
