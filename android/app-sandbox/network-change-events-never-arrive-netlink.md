---
devices: [YLE-W09]
component: Android's handling of route netlink groups for apps
status: observed
---

# Linux programs in an Android app don't notice network changes: netlink events never arrive, without an error

▤ Honor YLE-W09 · Android 16 (MagicOS 10) · Snapdragon 8 Gen 5 · Adreno 829

- **Symptom:** a program that waits for link, address or route changes hears nothing when a VPN connects or
  disconnects.
- **Cause:** an app's route netlink socket receives no change events. Joining a group with
  `NETLINK_ADD_MEMBERSHIP` reports success, which hides it. Only `bind` fails, with `EACCES`.
- **Fix:** in the app: listen with Android's `ConnectivityManager.NetworkCallback`, and send the changes on to
  the Linux programs.

## What to do

1. Register a `NetworkCallback` in the app.
2. On every callback, read the addresses and routes again and compare them with the last reading.
3. Send the difference to the programs' emulated netlink sockets. The page about
   [missing interfaces](chrome-webrtc-no-ice-candidates-netlink-refused.md) explains why you need those
   anyway.

Don't take a successful `NETLINK_ADD_MEMBERSHIP` as a sign that events will come.

## How to check

Join the link, address and route groups, turn a VPN on and off, and read the socket. Use a VPN rather than
Wi-Fi if you are connected through Wireless debugging: turning Wi-Fi off
[ends every program started over adb](programs-started-over-adb-die-with-wireless-debugging.md).

## Tested on

- ▤ Honor YLE-W09, on 26 October 2026, from xp, with its own netlink emulation turned off. No other device was
  tried.

**Also searched as:** `RTMGRP_LINK` · ip monitor · `RTM_NEWADDR`
