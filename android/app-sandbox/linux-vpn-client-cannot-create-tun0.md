---
devices: [PKM110]
component: Android's VpnService, Linux VPN clients
status: workaround-tested
---

# wg-quick, OpenVPN or tailscaled can't create tun0 in an Android app

📱 OPPO PKM110 · Android 16 (ColorOS 16) · Dimensity 8350 · Mali-G615

- **Symptom:** a Linux VPN client that runs inside an app can't open `/dev/net/tun` or set up its network interface.
- **Cause:** creating an interface and changing routes needs a right that Android gives no app (`CAP_NET_ADMIN`). Apps
  have to use Android's `VpnService` instead, which wants the addresses and routes before it hands out the interface.
  Linux clients set them afterwards.
- **Fix:** in an app that hosts Linux programs: stand in for `/dev/net/tun` and pass the packets to a `VpnService`.
  - **Workarounds for users:** use the VPN's Android app. It should cover the Linux programs too. Or run the client without
    an interface, as a proxy: `tailscaled --tun=userspace-networking` (not tried).

## What to do

If you host Linux programs, this order worked with unchanged `wg-quick` and OpenVPN:

1. Give the client one end of a `SOCK_SEQPACKET` socket pair in place of the tun device. It keeps packets apart, and
   `epoll` works on it.
2. Collect the addresses, routes and MTU that the client sets.
3. Call `VpnService.Builder.establish()` when the client brings the interface up, and again after each change. Copy
   packets between the socket pair and the interface.
4. Call `VpnService.protect()` on the client's own connection to its server. Otherwise its packets go into the tunnel
   again. A socket needs this if it has a mark (`SO_MARK`), or if the client's routes lead it around the tunnel.
5. Refuse `IFF_VNET_HDR` with `EINVAL`. wireguard-go then goes on without it.

**Limits:**

- Android runs one VPN at a time, and asks the user first. Yours replaces the user's own.
- A changed configuration dropped packets for 70 to 100 ms.
- With `addAllowedApplication()` and your own package, the VPN carries only your app's traffic.

## Tested on

- 📱 OPPO PKM110, 12 November 2026: WireGuard (`wg-quick` with wireguard-go) for one network and for all traffic, and
  OpenVPN with a static key. One WireGuard stream reached 31 to 42 Mbit/s, limited by the test setup.
- Not tried: tailscaled, `openconnect`, IPv6, Android's permission dialog, and other Android versions. The exact error
  each client prints without the stand-in wasn't recorded.

## References

- [VpnService](https://developer.android.com/reference/android/net/VpnService)
- [Userspace networking mode](https://tailscale.com/kb/1112/userspace-networking) in Tailscale's documentation

**Also searched as:** TUNSETIFF
