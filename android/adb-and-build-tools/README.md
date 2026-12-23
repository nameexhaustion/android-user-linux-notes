[Field guide](../../README.md) / [Android](../README.md)

# adb and build tools

Faults in adb, the NDK and Gradle, most of them met on ARM64 Linux.

## adb connections

| Symptom | Devices | Fix |
|---|---|---|
| [adb's server aborts when a USB phone is plugged in](adb-server-aborts-with-libusb-usb-device.md) | TB522FU, LDY-AN00 | In adb: check that the connection started, as upstream does. **Workarounds for users:** unset `ADB_LIBUSB` and restart the server |
| [Other apps can use the adb server you run on the phone or tablet itself](adb-server-on-device-open-to-other-apps.md) | YLE-W09 | In the app that runs adb: put its server on a private socket. **Workarounds for users:** set `ADB_SERVER_SOCKET`, or run `adb kill-server` after use |
| [adb reconnects several times a second to a device behind a dead tunnel](adb-reconnects-endlessly-through-dead-tunnel.md) | TB522FU | In the tunnel: refuse connections while the far side is gone. **Workarounds for users:** run `adb disconnect <host:port>` |
| [Connect adb to the device it runs on, after the port has changed](connect-adb-to-the-same-device.md) | SM-S731B, YLE-W09, CPH2343 | In the tool: scan 127.0.0.1, and compare boot ids |
| [Turn on Wireless debugging after a restart, before the phone is unlocked](turn-on-wireless-debugging-before-first-unlock.md) | SM-S731B, CPH2343 | In an app: a Direct Boot receiver that writes the setting. For your own test devices only |

## Tools run over adb

| Symptom | Devices | Fix |
|---|---|---|
| [A helper started over adb doesn't notice a lost connection](adb-helper-keeps-running-after-disconnect.md) | YLE-W09, TB336FU, PKM110 | In the tool: an `exec:` stream as its input, and pings |
| [`ln` says "Permission denied" in `/data/local/tmp`](ln-permission-denied-data-local-tmp.md) | YLE-W09, CPH2343, TB336FU | In the script: use `mkdir` for the lock |
| [A tool started over adb can't connect directly by UDP while a VPN or ad blocker runs](vpn-or-ad-blocker-catches-adb-shell-traffic.md) | TB522FU | In the tool: measure the public port of both ends. **Workarounds for users:** pause the VPN |
| [A `ContentObserver` never fires in a helper started from adb shell](contentobserver-silent-in-adb-shell-helper.md) | SM-S731B | In the app that owns the data: a Binder callback through its provider (tested only within one process) |
| [Network traffic is counted twice from `/proc/net/dev`](network-traffic-counted-twice-proc-net-dev.md) | YLE-W09, LDY-AN00, CPH2343, SM-S731B | In the monitor: skip tunnels, modem links and helper interfaces |

## Building on ARM64 Linux, and native libraries

| Symptom | Devices | Fix |
|---|---|---|
| [Android NDK on ARM64: `arm_neon.h` errors, "unable to find library -lgcc"](android-ndk-clang-errors-on-arm64-linux.md) | ARM64 PC or VM | Use the distribution's clang with the page's three options |
| [Gradle downloads an x86-64 `aapt2` on ARM64](android-gradle-aapt2-on-arm64-linux.md) | ARM64 PC or VM | Android Gradle Plugin 9.5 |
| [`libtermux.so` isn't aligned for 16 KB pages](termux-terminal-emulator-16-kb-page-size.md) | Not recorded | In the app's build: build it yourself with 16 KB alignment |

**Also known in adb:**

- Bugs that can crash its server

The details are left out on purpose. If you work on it, open an issue here to ask for
them, and don't post a trigger in it.

Some adb faults belong to one maker's system: Wireless debugging [stops when an OPPO phone is
locked](../../devices/oppo/oppo-wireless-debugging-stops-when-locked.md), or is [on but "Unavailable" after a Samsung phone
restarts](../../devices/samsung/samsung-wireless-debugging-unavailable-after-restart.md), and `adb install` [hangs on an Honor
phone](../../devices/honor/honor-adb-install-hangs-until-confirmed.md) or [waits for a tap on
OPPO](../../devices/oppo/oppo-coloros-adb-installs-and-permissions.md).
