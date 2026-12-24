---
devices: [TB522FU, LDY-AN00]
component: adb 34.0.5 server with ADB_LIBUSB=1
status: reproduced
---

# adb's server aborts when a USB phone is plugged in and `ADB_LIBUSB=1` is set

▤ Lenovo TB522FU · Android 16 or 17 (ZUXOS), running adb<br>
📱 Honor LDY-AN00 · Android 17 (MagicOS 11), on the cable

- **Symptom:** the adb server exits with status 134 as soon as a USB phone is plugged in. Devices
  connected over the network go with it, and restarting fails the same way while the phone is attached.
- **Cause:** adb found the phone but had no permission to open it. adb 34.0.5 then sends its first message
  anyway, and libusb aborts because there is no open device.
- **Fix:** in adb: check that the connection to the phone started before sending the first message, as
  [upstream does](https://android.googlesource.com/platform/packages/modules/adb/+/ce2026f6%5E%21/). Newer
  versions weren't tested here.
  - **Workarounds for users:** unset `ADB_LIBUSB` and restart the server, or give yourself access to the USB device.

## What to do

**In adb,** check that the transport started before sending the handshake.
[Upstream does this](https://android.googlesource.com/platform/packages/modules/adb/+/ce2026f6%5E%21/).

**If you use adb,** restart the server without the variable:

```sh
unset ADB_LIBUSB
adb kill-server
adb start-server
```

adb 34.0.5 then uses its own USB code, which is the default in Ubuntu's package. If you need libusb, allow
your user to write to the phone's USB device, normally with a udev rule. A server that could open the same
phone reached it over libusb.

## How to check

Run `adb server nodaemon` with the variable set. The output shows a failed read/write open, then an
assertion in libusb.

## Tested on

- Ubuntu's `adb` 1:34.0.5-12build1 in xp. The crash came once on plugging in and once on restarting.
- Newer adb versions were not tested here. Any device the server can't open should have the same effect, but only
  this phone was tried.

## References

- Fedora: [bug 2416721](https://bugzilla.redhat.com/show_bug.cgi?id=2416721), open, has the same abort in adb 35.0.2, while
  it sends its first message.

**Also searched as:** CNXN · exit 134 · SIGABRT
