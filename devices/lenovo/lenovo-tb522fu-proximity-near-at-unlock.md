---
devices: [TB522FU]
component: ZUXOS proximity sensor (ads610x0)
status: observed
---

# Proximity sensor reports "near" for a second when a Lenovo tablet is unlocked

▤ Lenovo TB522FU · Android 16 or 17 (ZUXOS) · Snapdragon 8 Elite

- **Symptom:** an app that reacts to a covered proximity sensor, for example by blanking its screen,
  does so by itself right after an unlock.
- **Cause:** unknown. The sensor reported "near" for 1.011 seconds with no deliberate cover. It may
  have been starting up, or a hand may have been at the edge of the screen.
- **Fix:** in the app: act only after two continuous seconds of "near", and cancel on "far". This
  would reject the recorded event but wasn't tried on the tablet.

## How to check

`adb shell dumpsys sensorservice` lists the last events of `Proximity Sensor Non-wakeup`. The false event
came about 0.9 seconds after the app started listening, during a face unlock.

## Tested on

- ▤ Lenovo TB522FU, 25 November 2026, one recorded event.
- A longer wait doesn't help where the sensor sends no event at all, as on
  [a Samsung phone](../samsung/samsung-proximity-sensor-ignores-a-hand.md).

**Also searched as:** `TYPE_PROXIMITY` · screen blanks by itself · cover gesture
