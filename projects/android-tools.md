[Field guide](../README.md) / [Projects](README.md)

# Android's developer tools: known faults

adb, the NDK and Gradle, mostly on ARM64 Linux. xp carries no patch for it.

## adb

| Symptom | Devices | Fix |
|---|---|---|
| [adb's server aborts when a USB phone is plugged in](../android/adb-and-build-tools/adb-server-aborts-with-libusb-usb-device.md) | TB522FU, LDY-AN00 | In adb: check that the connection started, as upstream does. **Workarounds for users:** unset `ADB_LIBUSB` and restart the server |
| [Other apps can use the adb server you run on the phone or tablet itself](../android/adb-and-build-tools/adb-server-on-device-open-to-other-apps.md) | YLE-W09 | In the app that runs adb: put its server on a private socket. **Workarounds for users:** set `ADB_SERVER_SOCKET`, or run `adb kill-server` after use |
| [adb reconnects several times a second to a device behind a dead tunnel](../android/adb-and-build-tools/adb-reconnects-endlessly-through-dead-tunnel.md) | TB522FU | In the tunnel: refuse connections while the far side is gone. **Workarounds for users:** run `adb disconnect <host:port>` |
| [Connect adb to the device it runs on, after the port has changed](../android/adb-and-build-tools/connect-adb-to-the-same-device.md) | SM-S731B, YLE-W09, CPH2343 | In the tool: scan 127.0.0.1, and compare boot ids |
| [Turn on Wireless debugging after a restart, before the phone is unlocked](../android/adb-and-build-tools/turn-on-wireless-debugging-before-first-unlock.md) | SM-S731B, CPH2343 | In an app: a Direct Boot receiver that writes the setting. For your own test devices only |

## Tools run over adb

| Symptom | Devices | Fix |
|---|---|---|
| [A helper started over adb doesn't notice a lost connection](../android/adb-and-build-tools/adb-helper-keeps-running-after-disconnect.md) | YLE-W09, TB336FU, PKM110 | In the tool: an `exec:` stream as its input, and pings |
| [A `ContentObserver` never fires in a helper started from adb shell](../android/adb-and-build-tools/contentobserver-silent-in-adb-shell-helper.md) | SM-S731B | In the app that owns the data: a Binder callback through its provider (tested only within one process) |
| [A tool started over adb can't connect directly by UDP while a VPN or ad blocker runs](../android/adb-and-build-tools/vpn-or-ad-blocker-catches-adb-shell-traffic.md) | TB522FU | In the tool: measure the public port of both ends. **Workarounds for users:** pause the VPN |
| [`ln` says "Permission denied" in `/data/local/tmp`](../android/adb-and-build-tools/ln-permission-denied-data-local-tmp.md) | YLE-W09, CPH2343, TB336FU | In the script: use `mkdir` for the lock |
| [A mirroring tool misses display changes on Android 17](../android/display-and-capture/display-listener-misses-changes-android-17.md) | YLE-W09, TB522FU | In the tool: look up the listener's event constants by name |
| [A command-line tool using MediaCodec crashes when it exits](../android/video/app-process-tool-crashes-at-exit-after-mediacodec.md) | PKM110 | In the tool: clean up, then end it with `_exit()` |
| [Programs started over adb die when Wireless debugging turns off](../android/app-sandbox/programs-started-over-adb-die-with-wireless-debugging.md) | YLE-W09 | None known. **Workarounds for users:** leave it on, and restart the helper after a reconnect |

## Building on ARM64 Linux

| Symptom | Devices | Fix |
|---|---|---|
| [Android NDK on ARM64: `arm_neon.h` errors, "unable to find library -lgcc"](../android/adb-and-build-tools/android-ndk-clang-errors-on-arm64-linux.md) | ARM64 PC or VM | Use the distribution's clang with the page's three options |
| [Gradle downloads an x86-64 `aapt2` on ARM64](../android/adb-and-build-tools/android-gradle-aapt2-on-arm64-linux.md) | ARM64 PC or VM | Android Gradle Plugin 9.5 |
