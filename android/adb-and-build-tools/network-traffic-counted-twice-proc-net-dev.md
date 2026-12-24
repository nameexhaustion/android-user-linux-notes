---
devices: [YLE-W09, LDY-AN00, CPH2343, SM-S731B]
component: Android network interfaces in /proc/net/dev
status: observed
---

# Network traffic is counted twice when you add up /proc/net/dev on Android

📱 OPPO CPH2343 · Android 13 (ColorOS 13)<br>📱 Honor LDY-AN00 · Android 17 (MagicOS 11)<br>▤ Honor YLE-W09 · Android 17 (MagicOS 11)<br>📱 Samsung SM-S731B · Android 17 (One UI 9)

- **Symptom:** a monitor that reads `/proc/net/dev` over adb shows two or three times the real traffic.
- **Cause:** the same bytes pass through several interfaces: a VPN over Wi-Fi, IPv4 inside IPv6, or the modem's
  internal links below the mobile data interface.
- **Fix:** in the monitor: add up only the interfaces at the edge, and skip those that carry other interfaces'
  traffic.

## What to do

| Skip | What it is |
|---|---|
| `lo` | traffic inside the device |
| `tun*`, `wg*`, `ipsec*`, `gre*`, `erspan*`, `ip_vti*`, `tunl*` | VPNs and other tunnels |
| `epdg*` | Wi-Fi calling, seen on the SM-S731B |
| `v4-*` | IPv4 carried over an IPv6-only network |
| `rmnet_ipa*`, `rmnet_mhi*` | the modem link below `rmnet_data*` on Snapdragon |
| names with `ifb` | helper interfaces, such as `hnifb0` on Honor devices |

Count `wlan*`, `p2p*`, the tethering interfaces, and mobile data: `rmnet_data*` on Snapdragon, `ccmni*` on
MediaTek and `rmnet0`, `rmnet1` and so on on Exynos.

Apps can't read this file. Inside an app, use `TrafficStats` or `NetworkStatsManager`.

## How to check

Read the file before and after a download of known size:

```sh
adb shell cat /proc/net/dev
```

## Tested on

- 8 December 2026: names and counters were read on all four devices. On the CPH2343, `rmnet_ipa0` showed about twice
  the bytes of `rmnet_data0`. On the LDY-AN00, a VPN's `tun0` had 575 MB that also went over Wi-Fi.
- The list was tested with made-up counters, not with a measured download.

## References

- [TrafficStats](https://developer.android.com/reference/android/net/TrafficStats)

**Also searched as:** v4-wlan0 · bandwidth monitor
