---
devices: [CPH2343, TB336FU]
component: OpenSSH server 10.1 and later, and the network between
status: workaround-tested
---

# SSH connects, then stops with "Connection timed out during banner exchange" (OpenSSH 10.1 and later)

📱 OPPO CPH2343 · Android 13 (ColorOS 13) · Snapdragon 695 · Adreno 619<br>
▤ Lenovo TB336FU · Android 15 (ZUI 17) · MediaTek MT6835 · Mali-G57 MC2

- **Symptom:** `ssh` reports "Connection established", waits, and ends with "Connection timed out during banner exchange".
  The same server could be reached through another machine on its network.
- **Cause:** the server's replies didn't arrive when they were marked as urgent. Since version 10.1, OpenSSH marks
  interactive traffic that way (DSCP class EF). Where on the route they got lost isn't known.
- **Fix:** on the server: set `IPQoS cs0`, which sends its packets with normal priority. Setting it on the client alone
  didn't help.

## What to do

On the server, as root:

1. Create `/etc/ssh/sshd_config.d/00-ipqos.conf` with this line:

   ```text
   IPQoS cs0
   ```

2. Check the configuration. This prints nothing if it is correct:

   ```sh
   /usr/sbin/sshd -t
   ```

3. Reload the server, on most systems with `systemctl reload ssh` or `systemctl reload sshd`.

`sshd` uses the first value it finds, so the file's name should sort before the others in that folder.

If you can't reach the server to change it, connect through a machine that can reach it: `ssh -J <other machine> <server>`.

## How to check

- **On the client,** `ssh -v` prints "Connection established" but never "Remote protocol version".
- **On the server,** `ss -tin` shows a connection whose send queue stays full (about 1,080 bytes here) while the retransmission
  count (`retrans`) rises. The server has answered, but the client never confirms it.
- **The setting in use:** `sshd -T | grep -i ipqos`, as root. It was `ipqos ef cs0` on the affected servers: EF for interactive
  sessions, normal priority for the rest.

A server that never answers has other causes. Then its send queue is empty.

## Details

| Setting | Direct logins |
|---|---|
| Server as installed (`ef cs0`) | Timed out on both devices |
| `IPQoS none` on the client only | Timed out on both devices |
| `IPQoS cs0` on the phone's server only | The phone worked, the tablet still timed out |
| `IPQoS cs0` on both servers | 3 of 3 worked on each device |

The client had received no data at all when it gave up, although the TCP connection was open. Logins to the same two servers
through another machine on their network worked before the change.

## Tested on

- 📱 OPPO CPH2343 and ▤ Lenovo TB336FU, on 25 December 2026, with OpenSSH 10.2p1 from Ubuntu running inside an app.
- One network route only. Two virtual machines reached directly over the same route answered normally.
- Where the packets were dropped wasn't traced, so the devices themselves aren't ruled out.
- The setting is OpenSSH's own default from 10.1 on, not specific to Android. No other systems were seen to fail.

## References

- [OpenSSH 10.1 release notes](https://www.openssh.com/txt/release-10.1): "major changes to handling of DSCP marking/IPQoS"
- [`IPQoS` in sshd_config](https://man.openbsd.org/sshd_config#IPQoS)

**Also searched as:** Expedited Forwarding · QoS · OpenSSH 10.2 · ssh hangs
