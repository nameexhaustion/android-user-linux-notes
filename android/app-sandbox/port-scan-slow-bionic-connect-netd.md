---
devices: [YLE-W09]
component: Android bionic connect() and netd
status: timing-tested
---

# Scanning local ports is slow on Android because `connect()` asks netd first

▤ Honor YLE-W09 · Android 16 (MagicOS 10) · Snapdragon 8 Gen 5

- **Symptom:** an app that tries many ports on `127.0.0.1` needs about 9 seconds for all of them. A Linux
  program on the same tablet needs about 3.
- **Cause:** Android's C library asks the network service `netd` before every `connect()`, so that `netd` can
  tie the socket to the right network. From Java, that made about 0.14 ms for each port, and loopback doesn't need it.
- **Fix:** in the app: for `127.0.0.1` only, make the `connect` system call directly from native code.

## What to do

```c
syscall(__NR_connect, fd, (struct sockaddr *)&addr, sizeof addr);
```

- **Keep the normal `connect()` for every other address.** Without `netd`'s mark, traffic can take the wrong
  network, for example past a VPN.
- **Scan the likely ports first.** Ports that Linux picks by itself are normally 32768 to 60999.

## Details

| Method | Time |
|---|---|
| Java sockets, all ports | 9 s |
| Linux program using glibc, all ports | 3 s |
| Direct system call | 35 µs per port, 0.56 s for 16,000 ports |

## Tested on

- ▤ Honor YLE-W09, Android 16, 21 October 2026. Other devices weren't timed.

## References

- [Connect adb to the device it runs on](../adb-and-build-tools/connect-adb-to-the-same-device.md), which needs such a scan

**Also searched as:** fwmark · port scan · localhost
