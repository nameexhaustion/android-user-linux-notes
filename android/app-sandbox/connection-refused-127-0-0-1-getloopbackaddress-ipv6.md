---
devices: [TB522FU, CPH2343]
component: Android InetAddress.getLoopbackAddress
status: workaround-tested
---

# "Connection refused" on 127.0.0.1 for a server bound to `InetAddress.getLoopbackAddress()`

▤ Lenovo TB522FU · Android 16 (ZUXOS) · Snapdragon 8 Elite

- **Symptom:** an app opens a local server without an error, but programs that connect to `127.0.0.1` get
  "Connection refused". A check for free ports calls a port free when it is taken.
- **Cause:** on Android, `InetAddress.getLoopbackAddress()` is the IPv6 address `::1`. On a desktop Java it
  is usually `127.0.0.1`, so the same code works there.
- **Fix:** in the app: name the IPv4 address yourself.

## What to do

```java
InetAddress loopback = InetAddress.getByAddress(new byte[] {127, 0, 0, 1});
ServerSocket server = new ServerSocket(0, 50, loopback);
```

- **Use the same address to test whether a port is free.** A listener on `127.0.0.1` doesn't stop you from
  binding the same port on `::1`.
- **Tests on a computer don't catch this.** Test the connection on Android.

## How to check

Log `InetAddress.getLoopbackAddress()` on the device, or look at the listener:

```sh
adb shell 'grep " 0A " /proc/net/tcp /proc/net/tcp6'
```

State `0A` means listening. A server that appears only in `tcp6` with the address `…01000000` is bound to
`::1`.

## Tested on

- ▤ Lenovo TB522FU, 4 December 2026: `adb: failed to connect to '127.0.0.1:…': Connection refused`.
- With the IPv4 address, connections worked the same day, with the app on an OPPO CPH2343.

## References

- [InetAddress.getLoopbackAddress](https://developer.android.com/reference/java/net/InetAddress#getLoopbackAddress())

**Also searched as:** localhost
