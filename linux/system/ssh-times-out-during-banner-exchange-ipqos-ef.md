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
  interactive traffic that way (DSCP class EF). Some networks drop such packets, and [an internet provider was found to do so](#a-provider-that-dropped-these-packets).
  Where they got lost here isn't known.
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

- **The route** (not tried here): run `ping -Q 184 <address>` from the server's side to the client's public address, and again
  without `-Q 184`. The number marks the packets as EF. If only the marked ones get lost, a network on the way drops them.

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

### A provider that dropped these packets

In October 2025 a user of OpenSSH 10.1 [reported the same fault][report]: the server's greeting never reached a client at home, with
any client version, while other networks worked. A packet capture on the outside of the home router showed that packets marked
EF didn't arrive there, so the user concluded that the internet provider dropped them. `IPQoS none` on the server helped. By
February 2026 [the marked packets came through again][resolved], with OpenSSH's defaults.

Networks may do this on purpose. [RFC 3246][rfc] says a network should drop all EF packets from a neighbour with which it
has agreed no rate for them. A later post asks OpenSSH to [change the default][default] for that reason.

## Tested on

- 📱 OPPO CPH2343 and ▤ Lenovo TB336FU, on 25 December 2026, with OpenSSH 10.2p1 from Ubuntu running inside an app.
- One network route only. Two virtual machines reached directly over the same route answered normally.
- Where the packets were dropped wasn't traced. It could be a network on the way, as in the report above, or the devices themselves.
- The setting is OpenSSH's own default from 10.1 on, not specific to Android. The report above is about an ordinary server.

## References

- [OpenSSH 10.1 release notes](https://www.openssh.com/txt/release-10.1): "major changes to handling of DSCP marking/IPQoS"
- [Report on the OpenSSH mailing list][report], October 2025, and [its outcome][resolved], February 2026
- ["Current behavior to set DSCP EF code point by default is harmful"][default], April 2026
- [RFC 3246, section 3][rfc]
- [`IPQoS` in sshd_config](https://man.openbsd.org/sshd_config#IPQoS)

[report]: https://lists.mindrot.org/pipermail/openssh-unix-dev/2025-October/042212.html
[resolved]: https://lists.mindrot.org/pipermail/openssh-unix-dev/2026-February/042358.html
[default]: https://lists.mindrot.org/pipermail/openssh-unix-dev/2026-April/042419.html
[rfc]: https://www.rfc-editor.org/rfc/rfc3246#section-3

**Also searched as:** Expedited Forwarding · QoS · OpenSSH 10.2 · ssh hangs · stuck in preauth · ISP drops packets · DSCP 46
