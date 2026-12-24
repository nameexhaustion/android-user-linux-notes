---
devices: [TB710FU]
component: Android's SELinux policy for route netlink sockets
status: workaround-tested
---

# WebRTC calls find no ICE candidates and getifaddrs lists nothing in Linux programs on Android 11 or later

▤ Lenovo TB710FU · Android 16 (ZUXOS 1.5) · Snapdragon 8 Gen 3 · Adreno 750

- **Symptom:** in Chrome for Linux inside an Android app, a WebRTC call gathers no ICE candidates and never
  connects. `ip link` and glibc's `getifaddrs` find no interfaces.
- **Cause:** Android 11 and later refuses an app two things on a route netlink socket: `bind`, and the
  request for the list of interfaces (`RTM_GETLINK`).
- **Fix:** in an app that hosts Linux programs: answer the refused requests yourself. In your own Android
  code: use Android's network classes.

## What to do

**To host Linux programs,** give them an emulated `NETLINK_ROUTE` socket. An app may still use enough to
fill in the answers:

| Refused | Still allowed |
|---|---|
| `bind` on a route socket | requests on a socket that isn't bound |
| `RTM_GETLINK`, `RTM_GETNEIGH` | `RTM_GETADDR` and `RTM_GETROUTE` |
| `SIOCGIFHWADDR` (hardware address) | `SIOCGIFNAME`, `SIOCGIFFLAGS` and `SIOCGIFMTU`, on an `AF_INET` socket |

Take the interface numbers from the `RTM_GETADDR` reply, and the names, flags and MTU from the ioctls. The
hardware addresses stay hidden, so put a placeholder there.

**In Android code,** use `NetworkInterface` or `ConnectivityManager`.

Changes of the network need separate work: see
[network change events never arrive](network-change-events-never-arrive-netlink.md).

## How to check

Run `ip link` in the Linux environment. Chrome logs `Could not bind NETLINK socket: Permission denied`.

## Tested on

- ▤ Lenovo TB710FU, on 1 October 2026, with Ubuntu programs run by xp. With emulated sockets, `ip addr`,
  `ip link` and `getifaddrs` worked, and a WebRTC loopback call in Chrome connected and sent video.

## References

- Android's [MAC address restrictions](https://developer.android.com/identity/user-data-ids).
- Selkie: [issue 14](https://github.com/droidc-dev/Selkie/issues/14) reports the same refusal breaking Node.js, `ip` and `hostname`.

**Also searched as:** `if_nameindex` · AddressTrackerLinux
