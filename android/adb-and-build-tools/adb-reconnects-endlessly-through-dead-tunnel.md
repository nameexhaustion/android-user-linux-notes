---
devices: [TB522FU]
component: adb 34.0.5, reconnecting to network devices
status: workaround-tested
---

# adb reconnects several times a second to a device behind a dead tunnel

▤ Lenovo TB522FU · Linux adb 34.0.5

- **Symptom:** a device reached through a tunnel or relay stays `offline`, and adb's log grows quickly. In our case
  it had about 18,800 connection resets.
- **Cause:** the local end of the tunnel accepts adb's connection and closes it, because the far side is gone. adb
  counts that as connected and tries again after about 250 ms, forever.
- **Fix:** in the tunnel or relay: stop listening while the far side is gone, so that connections are refused.
  - **Workarounds for users:** run `adb disconnect <host:port>`, then connect again when the tunnel is back.

## What to do

- **When the tunnel ends, close the listening socket.** adb then gives up: the device stays `offline` for about
  50 seconds and disappears from `adb devices`.
- **When the tunnel is back, listen again and run `adb connect`.** adb doesn't come back by itself.
- **Don't suspend for a slow answer.** Do it only when the far side is known to be gone.

## How to check

Look in adb's server log (`/tmp/adb.<uid>.log` on Linux) for the same port repeating several times a second.

## Details

| Local port | What adb 34.0.5 does |
|---|---|
| accepts, then resets | 127 attempts in 30 seconds, without an end |
| after `adb disconnect` | none in the next 10 seconds |
| refuses | gives up |
| listens again later | nothing in 15 seconds |

## Tested on

- 14 December 2026, with a private adb server and a small test listener on the TB522FU. A relay that behaves this
  way was built but not yet run with a real tunnel.
- Newer adb versions weren't checked.

**Also searched as:** adb offline · Connection reset by peer · ssh tunnel · reconnect loop · adb.log
