---
devices: [CPH2343, YLE-W09, TB336FU]
component: Android's SELinux policy for sockets and /proc/net
status: workaround-tested
---

# ss, netstat and lsof -i list no ports in an Android app ("Cannot open netlink socket")

📱 OPPO CPH2343 · Android 13 (ColorOS 13), kernel 5.4 · Snapdragon 695 · Adreno 619<br>
▤ Honor YLE-W09 · Android 17 (MagicOS 11)<br>
▤ Lenovo TB336FU · Android 15 (ZUI 17)

- **Symptom:** `ss` prints `Cannot open netlink socket: Permission denied`, or an empty list with exit status 0.
  Servers that are running don't appear.
- **Cause:** Android refuses apps both sources of the list: the netlink socket `NETLINK_SOCK_DIAG`, and the files in
  `/proc/net`.
- **Fix:** none in the tools. In an app that hosts Linux programs: record the addresses its programs bind, and supply
  `/proc/net/tcp` and the others itself.
  - **Workarounds for users:** list the ports over adb with the command below.

## What to do

**Over adb** the files in `/proc/net` are readable, so this works:

```sh
adb shell netstat -tulnpe
```

The program column stays `-`, because the adb shell can't look into other apps' processes. Use the user ID (uid) column:
`adb shell cmd package list packages -U` shows which app has which.

**In the app,** don't take an empty list as "no server is running". Connect to the port instead.

**To find the program behind a port** of your own app, take the inode from adb's list and compare it with the links in
`/proc/<pid>/fd` of your own processes. The app can read those. They look like `socket:[12345]`.

**If you host Linux programs,** xp does the following, as an option that is off by default:

1. Note the address at `bind`, `listen`, `connect` and `accept`.
2. When a program opens `/proc/net/tcp`, build the file from the sockets that are open at that moment.

`ss`, `netstat` and `lsof -i` then worked unchanged. On a Samsung SM-S731B this added 27 µs to each bind and listen and
35 µs to each connect and accept. Sending and receiving didn't get slower.

## Tested on

| Device | From the app | Over adb |
|---|---|---|
| 📱 OPPO CPH2343, October 2026 | netlink and every file in `/proc/net` refused | not recorded |
| ▤ Honor YLE-W09, 5 December 2026 | `/proc/net/tcp` and `tcp6` refused | files readable, netlink refused |
| ▤ Lenovo TB336FU, 5 December 2026 | not recorded | files readable, netlink refused |

xp's own listing was tested on the 📱 Samsung SM-S731B on 29 November 2026.

## References

- [Android 10 privacy changes](https://developer.android.com/about/versions/10/privacy/changes#proc-net-filesystem):
  apps can't read `/proc/net`
