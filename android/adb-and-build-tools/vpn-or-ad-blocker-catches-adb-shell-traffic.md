---
devices: [TB522FU]
component: "Android VPN routing for the shell user"
status: workaround-tested
---

# A tool started over adb can't connect directly by UDP while a VPN or ad blocker runs

▤ Lenovo TB522FU · Android 17 (ZUXOS 2.5)

- **Symptom:** a screen-sharing or remote-control tool falls back to a slower connection when the two devices reach
  each other over the internet.
- **Cause:** the tool guessed the device's public UDP port from its local one, and the two differed. An ad blocker such
  as AdGuard works as a VPN on the device, and it also carries the traffic of Android's shell user, as which the
  tool's helper runs.
- **Fix:** in the tool: measure the public address and port of both ends, from the same sockets that you use afterwards.
  - **Workarounds for users:** pause the VPN or ad blocker while you use the tool, then open the connection again.

## What to do

- **Measure, don't guess.** Let each end send a packet to a server that reports the address and port it came from. Keep that
  socket open and use it for the direct connection.
- **Look up the route from the helper itself.** Your app's own network state doesn't show it: the VPN may leave out your
  app and still cover the shell user.
- **Keep a connection over TCP or adb** for networks where this fails too, and show the user which path is in use.
- **Don't go by the name of the active VPN.** After AdGuard was paused, Android still named it as the active VPN, although
  the route had changed.

## How to check

```sh
adb shell ip -4 route get <public address of the other device>
```

`dev tun0` means that the VPN takes the traffic, `dev wlan0` that it doesn't. An address in your own network can still go
through `wlan0` while the VPN runs.

## Details

| AdGuard on the TB522FU | Direct UDP |
|---|---|
| On, port guessed from the local one | No packet arrived, 2 of 2 tries |
| On, both public ports measured | Worked, 2 of 2 tries |
| Paused | Connected in 1.5 seconds, one try |

Which device changed the port, the VPN or a router, isn't known.

## Tested on

- 20 December 2026, between the TB522FU and an ▤ Honor YLE-W09, with a third device reporting the ports. Other VPN apps and
  networks weren't tested.

**Also searched as:** VpnService · ip route get · `app_process` · scrcpy · shell uid 2000
