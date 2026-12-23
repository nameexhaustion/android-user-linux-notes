---
devices: [SM-S731B]
component: Wireless debugging (adbd) on One UI 9
status: workaround-tested
---

# Wireless debugging is on but "Unavailable" after restarting a Galaxy phone

📱 Samsung SM-S731B · Android 17 (One UI 9) · Exynos 2400 · Xclipse 940

- **Symptom:** after a restart, the Wireless debugging switch is on, but the page shows "Unavailable" or port 0.
  No computer can connect, also after unlocking.
- **Cause:** at startup Android found no Wi-Fi yet and didn't start the debugging service. The service didn't
  start listening when Wi-Fi arrived. Why isn't known.
- **Fix:** in an app that may write secure settings: turn the switch off and on once Wi-Fi is connected.
  - **Workarounds for users:** turn **Wireless debugging** off and on in Developer options.

## What to do

Turn the switch off and on in Settings. With USB debugging on, a cable should do the same (not tried):

```sh
adb shell settings put global adb_wifi_enabled 0
sleep 1.5
adb shell settings put global adb_wifi_enabled 1
```

An app needs the `WRITE_SECURE_SETTINGS` permission for this. It should also:

- **wait until Wi-Fi is connected,** and do it at most once for each new connection, because it disconnects every
  computer in use;
- **save a note before it turns the switch off,** so that it can turn it on again if it is stopped in between.

## How to check

The Wireless debugging page shows an address and a port that isn't 0. Don't rely on the system property
`service.adb.tls.port`: it was empty on this phone even when debugging worked.

## Details

- Without the change, there was still no port more than seven minutes after unlocking.
- Turning the switch off and on brought up a port in about half a second in three restarts, 1, 5 and 30 seconds after Wi-Fi
  had connected.

## Tested on

- 📱 Samsung SM-S731B, 18 and 19 December 2026. No other device has shown this.

## References

- [Turn on Wireless debugging before the first unlock](../../android/adb-and-build-tools/turn-on-wireless-debugging-before-first-unlock.md)
