---
devices: [SM-S731B, YLE-W09, CPH2343]
component: Android Wireless debugging, adb on the same device
status: workaround-tested
---

# Connect adb to the device it runs on, after the port has changed

📱 Samsung SM-S731B · Android 17 (One UI 9)<br>▤ Honor YLE-W09 · Android 17 (MagicOS 11)<br>📱 OPPO CPH2343 · Android 13 (ColorOS 13)

- **Symptom:** a terminal app with adb wants to connect to its own phone. Wireless debugging uses a new port each
  time it starts, and `adb devices` can show other devices under `127.0.0.1` too.
- **Cause:** Android picks a free port. A tunnel or `adb forward` to another device is also a local port.
- **Fix:** in the tool: try the last port, then scan for the new one, and compare the boot id to be sure
  that it is this device.

## What to do

First pair once: in Developer options, open **Wireless debugging**, choose **Pair device with pairing code**, and
run `adb pair 127.0.0.1:<port>` with the port from that dialog.

1. **Try the last known port.**
2. **Scan `127.0.0.1`,** ports 32768 to 60999 first. A scan can take
   [seconds or less than one](../app-sandbox/port-scan-slow-bionic-connect-netd.md).
3. **Ask each open port whether it is adb.** Send adb's `CNXN` message. Wireless debugging answers `STLS`, and
   older network adb answers `AUTH` or `CNXN`.
4. **Connect:** `adb connect 127.0.0.1:<port>`.
5. **Check that it is this device.** Both commands must print the same id:

   ```sh
   cat /proc/sys/kernel/random/boot_id
   adb -s 127.0.0.1:<port> exec-out cat /proc/sys/kernel/random/boot_id
   ```

6. **Remove the old entry:** `adb disconnect 127.0.0.1:<old port>`. Otherwise it can stay as `offline`.

If adb says only "failed to connect" within a tenth of a second, the port is right but the key isn't paired.

## Tested on

- 📱 Samsung SM-S731B, 19 December 2026: the scan found the port in 180 to 359 ms.
- 4 December 2026: reconnecting after the port had moved took 2.7 seconds, through a tunnel to another device.
- ▤ Honor YLE-W09, 4 December 2026: an unpaired key failed after 40 to 80 ms.

## References

- [Connect to a device over Wi-Fi](https://developer.android.com/tools/adb#connect-to-a-device-over-wi-fi)
- [adb protocol](https://android.googlesource.com/platform/packages/modules/adb/+/refs/heads/main/docs/dev/protocol.md)

**Also searched as:** localhost · Wireless debugging port · Termux
