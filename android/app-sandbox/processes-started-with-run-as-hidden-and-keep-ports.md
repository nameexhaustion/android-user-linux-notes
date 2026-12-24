---
devices: [PKM110]
component: Android run-as, SELinux domain runas_app
status: workaround-tested
---

# Programs started with `run-as` survive an app update, keep their ports and are invisible to the app

📱 OPPO PKM110 · Android 16 (ColorOS 16) · Dimensity 8350 · Mali-G615

- **Symptom:** after a debugging session, the app's own server can't bind its port, although the app finds no
  other process. Clients get odd errors from the old copy, for example
  `kex_exchange_identification: Connection reset by peer` from a leftover SSH server.
- **Cause:** a program started with `adb shell run-as` has the app's user id but runs in another SELinux
  domain. `adb install -r` doesn't stop it, and Android hides it from the app's view of `/proc`.
- **Fix:** in your test scripts: stop everything you started with `run-as` before you reinstall the app. In
  the app: don't take a missing `/proc/<pid>` as proof that a process has ended.

## What to do

1. List the leftovers from a computer. Their label contains `runas_app`:

   ```sh
   adb shell ps -A -Z | grep runas_app
   ```

2. Stop each one as the same app: `adb shell run-as <package> kill <pid>`.
3. **In the app, use `kill(pid, 0)`** to ask whether a process exists:

| Result | Meaning |
|---|---|
| success | alive, and you may signal it |
| `EACCES` | alive in the other domain, hidden from you |
| `EPERM` | alive, belongs to another user id |
| `ESRCH` | gone |

## Details

`run-as` differs from the app in other ways, so a test that passes there may fail in the app, or the other
way round:

- **Paths:** use `/data/data/<package>` rather than `/data/user/0/<package>`. In our tests with the second
  form, hard links failed, and `dpkg` stopped because of it.
- **Shared storage:** a program under `run-as` doesn't see the phone's shared files the way the app does.

## Tested on

- 📱 OPPO PKM110, Android 16, 29 October 2026.
- Not compared across Android versions.

**Also searched as:** `untrusted_app` · hidepid · address already in use
