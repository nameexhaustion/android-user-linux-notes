---
devices: [SM-S731B]
component: One UI Palm Proximity Sensor
status: observed
---

# Samsung proximity sensor doesn't react when you cover the phone with your hand

📱 Samsung SM-S731B · Android 17 (One UI 9) · Exynos 2400 · Xclipse 940

- **Symptom:** an app that waits for the proximity sensor gets no "near" event when a hand or finger
  covers the top of the phone.
- **Cause:** the public sensor is a virtual one that detects an ear or cheek from the touchscreen. The
  real optical sensor needs a permission that only Samsung's own apps can have.
- **Fix:** in the app: offer another control, such as a button or a double tap. No way for an ordinary app to
  use the optical sensor is known.

## How to check

`adb shell dumpsys sensorservice` lists `Palm Proximity Sensor version 2` as the only public proximity
sensor. While you cover the phone, logcat shows lines with `[EARPROXIMITY]`, such as
`ignore sensor events`.

## Details

The virtual sensor combines the touchscreen's hover level with the call gesture. It reported "near" once, at
hover level 4, and ignored levels 1 and 2. `getDefaultSensor(TYPE_PROXIMITY, false)`, which asks for a
sensor that doesn't wake the phone, returns null. The optical sensor, an STK33F11, requires
`com.samsung.permission.SSENSOR`.

## Tested on

- 📱 Samsung Galaxy S25 FE (SM-S731B), One UI 9, 27 November 2026. A phone in a pocket or face down wasn't
  tested.

## References

Android's documentation of
[TYPE_PROXIMITY](https://developer.android.com/reference/android/hardware/Sensor#TYPE_PROXIMITY).
