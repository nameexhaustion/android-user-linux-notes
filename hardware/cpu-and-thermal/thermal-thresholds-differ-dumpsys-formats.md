---
devices: [TB522FU, YLE-W09, LDY-AN00, CPH2343, SM-S731B]
component: Temperature limits in Android's thermal service
status: observed
---

# A temperature monitor warns too early, too late or not at all: every device has its own limits

▤ Lenovo TB522FU · Android 17 (ZUXOS 2.5) · Snapdragon 8 Elite<br>
▤ Honor YLE-W09 · Android 17 (MagicOS 11) · Snapdragon 8 Gen 5<br>
📱 Honor LDY-AN00 · Android 17 (MagicOS 11) · MediaTek MT6993<br>
📱 OPPO CPH2343 · Android 13 (ColorOS 13) · Snapdragon 695<br>
📱 Samsung SM-S731B · Android 17 (One UI 9) · Exynos 2400

- **Symptom:** a monitoring app with fixed warning temperatures is wrong on some devices. On an OPPO phone a parser
  for `dumpsys thermalservice` finds no limits. On a Samsung phone the "hottest chip" isn't the processor.
- **Cause:** each maker sets its own limits, leaves some out, and may print them in an older format. The list of
  sensors differs too.
- **Fix:** in the monitoring app: read the limits from the device, accept both formats, and choose the processor's
  sensors by type.

## What to do

1. **Read the limits** with `adb shell dumpsys thermalservice`. A limit of `NaN` means that the maker set none. Don't
   replace it with a guess.
2. **Accept both formats.** Most devices print `TemperatureThreshold{mType=…}`. The OPPO CPH2343 prints records with
   `.hotThrottlingThresholds`.
3. **Read the block `Current temperatures from HAL`.** The block `Cached temperatures` can be old: on the SM-S731B it
   gave 41.6 °C for the processor while current readings were above 45 °C.
4. **Show the processor by its type (CPU),** not as the hottest value. On the SM-S731B the mobile radio's amplifier
   (`PA`) was warmer than the processor in all 15 readings.

## Details

Limits in °C. A dash means that the maker set none.

| Device | Processor: severe | critical | shutdown | Surface ("skin"): severe | critical |
|---|---|---|---|---|---|
| ▤ Lenovo TB522FU | 105 | — | 125 | 50 | 60 |
| ▤ Honor YLE-W09 | 105 | — | 125 | 43 | 48 |
| 📱 Honor LDY-AN00 | 85 | 90 | 117 | 43 | 48 |
| 📱 OPPO CPH2343 | 95 | — | 115 | 40 | — |
| 📱 Samsung SM-S731B | — | — | — | 45 | 47 |

The CPH2343 also has a second surface limit of 45 °C for its front, back and frame.

**The SM-S731B shows one processor temperature,** named `AP`. The adb shell can't read the kernel's own sensors there,
so a short peak or a single hot core can go unseen.

## Tested on

- All five devices on 7 December 2026, two or three readings each. They are the configured limits: no device was heated
  to see what happens at them.
- A device can also slow down below these limits. See
  [CPU runs at half speed while Android reports thermal status 0](cpu-limits-while-thermal-status-none.md).

## References

- [Thermal mitigation](https://source.android.com/docs/core/power/thermal-mitigation) in Android's documentation, with
  the meaning of each level
