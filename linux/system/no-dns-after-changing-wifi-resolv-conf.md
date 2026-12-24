---
component: "/etc/resolv.conf in a Linux environment on Android"
status: observed
---

# Linux programs on Android have no internet after you change the Wi-Fi network

Linux environments on Android

- **Symptom:** in a Linux environment inside an Android app, or in a chroot, the browser loads nothing after you join
  another Wi-Fi network. Android's own apps work.
- **Cause:** Linux programs read the DNS server from `/etc/resolv.conf`. The file was written once, at the start, and
  still names the old network's server, which you can't reach any more.
- **Fix:** in the app that hosts the Linux environment: rewrite the file whenever Android's default network changes.
  - **Workarounds for users:** restart the environment, or put a reachable server into the file:
    `echo 'nameserver 1.1.1.1' | sudo tee /etc/resolv.conf`

## What to do

1. Register a callback with `ConnectivityManager.registerDefaultNetworkCallback`. It covers Wi-Fi, mobile data and
   VPNs.
2. In `onLinkPropertiesChanged`, take `LinkProperties.getDnsServers()` and write one `nameserver` line for each.
3. Write a new file and rename it over the old one, so that no program reads half a file.
4. If the user has edited the file, leave it alone. A comment in the first line can mark your own version.
5. Keep the old file while there is no network.

A public DNS server written by hand doesn't know the names of a home or company network.

Programs that listen for network changes need more than this. See
[network change events never arrive](../../android/app-sandbox/network-change-events-never-arrive-netlink.md).

## How to check

```sh
cat /etc/resolv.conf
getent hosts example.org                      # fails with this fault
curl -sI http://1.1.1.1 | head -1             # still answers
```

## Tested on

- Seen with Chrome for Linux in xp, on 9 October 2026. The device and a test after the change weren't recorded.

**Also searched as:** Temporary failure in name resolution · `ERR_NAME_NOT_RESOLVED` · proot
