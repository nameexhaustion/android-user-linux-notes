---
devices: [TB522FU, PKM110, LDY-AN00, YLE-W09]
component: Android battery service (BatteryManager), vendor values
status: workaround-tested
---

# Battery monitor shows negative watts while charging, or 0 W, because the vendor reports current differently

▤ Lenovo TB522FU · Android 17 (ZUXOS) · Snapdragon 8 Elite<br>
▤ Honor YLE-W09 · Android 16 (MagicOS 10) · Snapdragon 8 Gen 5<br>
📱 Honor LDY-AN00 · Android 17 (MagicOS 11) · MediaTek MT6993<br>
📱 OPPO PKM110 · Android 16 (ColorOS 16) · Dimensity 8350

- **Symptom:** an app shows a charging battery as losing power, or shows 0 W although it is charging.
- **Cause:** Android defines the current as microamps, positive while charging. The Lenovo tablet and
  the OPPO phone report the opposite sign, and both Honor devices report milliamps.
- **Fix:** in the app: confirm the sign with the charge counter and work out the unit before you
  calculate watts.

## What to do

1. **Sign:** while the device is plugged in, compare the sign of `BATTERY_PROPERTY_CURRENT_NOW` with the
   change in `BATTERY_PROPERTY_CHARGE_COUNTER`. If the counter rises while the current stays negative,
   the sign is inverted. Don't rely on the plug alone: a weak charger can really drain the battery.
2. **Unit:** treat a value above about 30,000 as microamps, since no battery here carries 30 A. When the
   device is unplugged and in use, a value between 50 and 30,000 means milliamps. Remember the unit once
   you know it, because readings near zero fit both.
3. **Several readings:** take more than one before you store either answer for the device.

xp's system monitor works this way.

## How to check

```sh
adb shell dumpsys battery | grep -E 'status|level|voltage|[Cc]harge counter'
adb shell service call batteryproperties 1 i32 2
```

The second command returns the raw current in the reply's 64-bit value. Repeat both while charging: the
charge counter must rise.

## Details

Android documents
[positive current for charging, in microamps](https://developer.android.com/reference/android/os/BatteryManager#BATTERY_PROPERTY_CURRENT_NOW).

| Device | Raw current | State | What it means |
|---|---|---|---|
| ▤ TB522FU | −3,963,000 at 4.275 V | charging, 78% to 79% | sign inverted; about 16.9 W into the battery |
| 📱 PKM110 | +600 mA | unplugged | sign inverted |
| 📱 LDY-AN00 | 762 | plugged in, battery full, about +3 W | milliamps |
| ▤ YLE-W09 | −19 and −23 | idle | milliamps |
| 📱 SM-S731B (Samsung) | −2,343 to +5,468 | plugged in, not charging | microamps, as documented |

**Wrong unit.** On the LDY-AN00 a remote monitor that took the milliamps for microamps showed 0.0 W, while
the phone's own monitor showed +3.0 W: the result was 1,000 times too small.

**Wrong sign.** On the TB522FU the charge counter rose from 9,821,000 to 9,924,000 µAh while the current
read negative, so the battery was charging.

**Other values differ too.** Some OPPO devices report the voltage in volts and others in millivolts, and
some devices report the charge in milliamp hours instead of microamp hours.

**A charger can be missing.** On the Lenovo TB336FU, the charger's entry in `/sys/class/power_supply` has the type
`USB_DCP`. A monitor that looked only for `USB`, `Mains` and `Wireless` found no charger. Accept the other `USB_` types
too, or read the `powered` lines of `dumpsys battery`.

**Battery power isn't charger power.** On the LDY-AN00 five readings at 75% charge gave 3.964–4.089 A at
4.474 V, or 17.7–18.3 W into the battery. Neither those readings nor the charger's advertised limits tell
what the charger delivers at the socket, and the shell couldn't read the input side. `dumpsys battery` gave 0
for both the charger's maximum current and its maximum voltage during that time.

## Tested on

- ▤ Lenovo TB522FU on 13 December 2026: five readings of the counter, four of the current.
- 📱 Honor LDY-AN00 on 7 and 9 December 2026. The 0 W and 3 W readings are one pair.
- ▤ Honor YLE-W09, 📱 OPPO PKM110 and 📱 Samsung SM-S731B: single readings from the same series of tests.
- ▤ Lenovo TB336FU, Android 15, 5 December 2026: the charger's type only.
- The rules above passed tests with recorded values. They weren't watched on a device through plugging
  in and unplugging.

**Also searched as:** `CURRENT_NOW` · `CHARGE_COUNTER` · charging current
