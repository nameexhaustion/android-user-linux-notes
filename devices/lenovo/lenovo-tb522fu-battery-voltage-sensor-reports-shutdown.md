---
devices: [TB522FU]
component: ZUXOS thermal HAL (vbat sensor)
status: observed
---

# Thermal service reports "Shutdown" for the battery voltage of a healthy Lenovo tablet

▤ Lenovo TB522FU · Android 17 (ZUXOS) · Snapdragon 8 Elite

- **Symptom:** a monitoring app or `dumpsys thermalservice` shows the sensor `vbat` at the highest
  alarm level, Shutdown (6), while the tablet works normally.
- **Cause:** the maker's thermal layer sets the flag although the voltage is far above its own limits.
  Why is unknown.
- **Fix:** in the monitoring app: ignore the flag unless the value has really passed the sensor's threshold.

## How to check

In `adb shell dumpsys thermalservice`, read `vbat` under `Current temperatures from HAL` and compare it with
its thresholds. Here it read 4.465 V with status 6, while the thresholds were 3.2 V (severe) and 3.0 V
(shutdown), both for low voltage. The overall
thermal status was 0 (none). The block of cached values showed 0.001 V, so don't use it.

The flag is no sign of overheating, and it doesn't explain
[CPU limits](../../hardware/cpu-and-thermal/cpu-limits-while-thermal-status-none.md) on this tablet.

## Tested on

- ▤ Lenovo TB522FU, ZUXOS on Android 17, 7 December 2026.

**Also searched as:** `THROTTLING_SHUTDOWN`
