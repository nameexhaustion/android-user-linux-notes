---
devices: [TB336FU]
component: Android's app freezer and systemd's service watchdog
status: workaround-tested
---

# systemd kills journald or logind with "Watchdog timeout (limit 3min)!" after the Android app was in the background

▤ Lenovo TB336FU · Android 15 (ZUI 17) · MediaTek MT6835 · Mali-G57

- **Symptom:** you return to an app that runs a Linux system with systemd. `systemd-journald` or
  `systemd-logind` has just been killed with SIGABRT, and sessions may be gone.
- **Cause:** Android froze the app. Its clock ran on, which it doesn't do during suspend, so systemd finds
  that the services have been silent for longer than their watchdog allows.
- **Fix:** in an app that hosts Linux: start systemd with `--service-watchdogs=no`.
  - **Workarounds for users:** turn the service watchdogs off in the running system with one command.

## What to do

**If you start systemd yourself,** for example in an app that hosts Linux, pass the option
`--service-watchdogs=no`. systemd 259 has no setting for it in `system.conf`.

**If you use such a system,** turn them off while it runs. This lasts until systemd starts again:

```sh
sudo systemctl service-watchdogs no
```

The cost is that systemd no longer restarts a service that hangs. It still restarts one that exits.

## How to check

```sh
journalctl -b | grep 'Watchdog timeout'
```

The time of the message is the moment the app came back.

## Details

systemd measures the watchdog with `CLOCK_MONOTONIC`. That clock stands still while a computer is suspended,
so a laptop doesn't show this fault. A frozen app isn't suspended: the rest of the device runs, and the clock
with it.

After logind was killed, its replacement logged `Leader of session 'c1' is gone while deserializing` and the
session was lost.

## Tested on

- ▤ Lenovo TB336FU, on 19 and 20 November 2026, with systemd 259 run by xp.
- With the option set, a test service with `WatchdogSec=10` that never reported stayed up for 30 s.
