---
devices: [CPH2343]
component: ColorOS 13 USB mode and adbd
status: workaround-tested
---

# Wireless debugging disconnects when an OPPO phone is locked and doesn't reconnect

📱 OPPO CPH2343 · Android 13 (ColorOS 13) · Snapdragon 695 · Adreno 619

- **Symptom:** adb over Wi-Fi drops when the phone sleeps. New connections are refused even after
  unlocking, although the phone answers on the network and the Wireless debugging switch is still on.
- **Cause:** with USB debugging off, ColorOS changes the USB mode when the phone locks. That stops the
  debugging service, which serves both USB and Wi-Fi.
- **Fix:** none known.
  - **Workarounds for users:** keep **USB debugging** on together with Wireless debugging.

## What to do

1. In Developer options, turn on USB debugging, then Wireless debugging.
2. If the connection is already lost, turn Wireless debugging off and on, then connect to the new port it
   shows.

**Be aware:** with USB debugging on, computers you have authorized before can also use adb over a cable.
You can remove them with **Revoke USB debugging authorizations**.

## How to check

Lock the phone with the power button, wait ten seconds, then ping it and connect with adb. With this fault
the ping succeeds and adb is refused. In logcat the USB function changes to `none` and then to `midi`.

## Details

| USB debugging | Power | Result after locking |
|---|---|---|
| off | charger | Refused, also after unlocking. Wi-Fi still answered. |
| off | battery | The open shell closed, and the phone was offline after ten seconds. |
| on | battery | New connections worked after 10 and 68 seconds, and an open shell survived 70 seconds. |

## Tested on

- 📱 OPPO CPH2343, ColorOS 13, 12 December 2026, one run for each row. The longest test with the phone
  locked was 70 seconds.
- This may not carry over to other makers. On ▤ Honor YLE-W09, turning on Wireless debugging turned USB
  debugging off.

**Also searched as:** connection refused · sleep
