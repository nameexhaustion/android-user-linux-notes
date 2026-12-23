---
devices: [YLE-W09, CPH2343]
component: Android Direct Boot
status: workaround-tested
---

# An SSH server in an app can't be reached after a restart until someone unlocks the device

▤ Honor YLE-W09 · Android 17 (MagicOS 11) · Snapdragon 8 Gen 5 · Adreno 829<br>
📱 OPPO CPH2343 · Android 13 (ColorOS 13) · Snapdragon 695 · Adreno 619

- **Symptom:** a phone or tablet used as a small server restarts, for example after an update. Connections time out or
  are refused until someone types the PIN.
- **Cause:** until the first unlock, Android starts only apps made for it (Direct Boot), and an app's normal files stay
  locked. If Wi-Fi was off, it may also stay off: the YLE-W09 asked for the PIN to turn it on.
- **Fix:** in the app: start the server from a `directBootAware` component, with its files in device-protected storage.
  - **Workarounds for users:** leave Wi-Fi on when you restart, and choose a server app that can start before the first
    unlock.

**Be aware:** files in device-protected storage can be read before the PIN is entered, also on a stolen device. Keep
only what the server needs there, never your whole home folder.

## What to do

1. Receive `LOCKED_BOOT_COMPLETED` in a receiver with `android:directBootAware="true"`, and start the service from it.
2. Store the server's programs, settings and keys through `createDeviceProtectedStorageContext()`. Don't touch the
   normal storage before `ACTION_USER_UNLOCKED`.
3. Start listening even without a network. The server then accepts connections once Wi-Fi is back.
4. If something has to happen when the network appears, register
   `ConnectivityManager.registerNetworkCallback(request, pendingIntent)`. A few timed retries can all be over before
   Wi-Fi connects (read in the code, not tried).

## How to check

Restart, leave the device locked and connect. Over adb, `adb shell am get-started-user-state 0` prints `RUNNING_LOCKED`
until the first unlock.

`run-as` may fail in this state, as [the page on wireless
debugging](../adb-and-build-tools/turn-on-wireless-debugging-before-first-unlock.md#how-to-check) explains.

## Tested on

- ▤ Honor YLE-W09, 18 December 2026: an SSH login worked before the first unlock, with Wi-Fi on at the restart. After a
  restart with Wi-Fi off, the server had started at 21 seconds, but could be reached only after someone had unlocked the tablet
  and turned Wi-Fi on.
- 📱 OPPO CPH2343, 19 December 2026: an SSH login worked while the phone was still locked.
- Wi-Fi that comes back while the device is still locked wasn't tested.

## References

- [Support Direct Boot mode](https://developer.android.com/privacy-and-security/direct-boot)
