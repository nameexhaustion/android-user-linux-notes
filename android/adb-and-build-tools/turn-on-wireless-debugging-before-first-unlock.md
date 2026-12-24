---
devices: [SM-S731B, CPH2343]
component: Android Wireless debugging and Direct Boot
status: workaround-tested
---

# Turn on Wireless debugging after a restart, before the phone is unlocked

📱 Samsung SM-S731B · Android 17 (One UI 9) · Exynos 2400 · Xclipse 940<br>📱 OPPO CPH2343 · Android 13 (ColorOS 13) · Snapdragon 695 · Adreno 619

- **Symptom:** Android can turn Wireless debugging off at a restart. A phone that you control from another
  room is then out of reach until someone unlocks it.
- **Cause:** normal apps start only after the first unlock. An app that supports Direct Boot can start earlier.
- **Fix:** in an app: receive `LOCKED_BOOT_COMPLETED` in a `directBootAware` receiver and set
  `adb_wifi_enabled` to 1.

**Be aware:** every computer paired with the phone then gets a shell before the first unlock, also on a lost or
stolen phone in reach of a known Wi-Fi network. Files protected by the screen lock stay encrypted until then. Do this only on
your own test devices.

## What to do

1. Declare `RECEIVE_BOOT_COMPLETED` and `WRITE_SECURE_SETTINGS`, and a receiver with
   `android:directBootAware="true"` for `android.intent.action.LOCKED_BOOT_COMPLETED`.
2. Grant the permission once from a computer:

   ```sh
   adb shell pm grant <package> android.permission.WRITE_SECURE_SETTINGS
   ```

3. Wait until Wi-Fi is connected, then write the setting:

   ```java
   Settings.Global.putInt(getContentResolver(), "adb_wifi_enabled", 1);
   ```

4. Store the app's own state with `createDeviceProtectedStorageContext()`. Its normal files can't be read yet.

Android still applies its own rules. It may ask whether you trust this Wi-Fi network, so turn the switch on by hand
there once and choose **Always allow**.

## How to check

Restart the phone, leave it locked and connect from a paired computer. While it is locked,
`adb shell dumpsys user` shows `RUNNING_LOCKED`.

**`run-as` may not work yet.** On the CPH2343, it checked the app's normal folder, which is still locked, even when asked
for files in device-protected storage. Until the first unlock, use `adb shell dumpsys activity services <package>` to see
whether the app's service runs. Copy any files you need before the restart.

## Tested on

- 📱 Samsung SM-S731B, 19 December 2026: an adb shell worked in the state `RUNNING_LOCKED`. This phone may also need
  [the switch turned off and on](../../devices/samsung/samsung-wireless-debugging-unavailable-after-restart.md).
- 📱 OPPO CPH2343, December 2026: Wireless debugging came up after two restarts. `run-as` was tried on this phone
  only, on 19 December.

## References

- [Support Direct Boot mode](https://developer.android.com/privacy-and-security/direct-boot)

**Also searched as:** run-as while locked
