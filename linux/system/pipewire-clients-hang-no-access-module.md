---
component: PipeWire servers with a reduced configuration or inside an app
status: workaround-tested
---

# Every program hangs when it connects to a small or embedded PipeWire server

Linux and Android · seen with PipeWire 1.6.2

- **Symptom:** the server runs and its socket is there, but each program that connects waits forever, without an error.
- **Cause:** PipeWire gives a new client no permissions and holds it until a module decides. If the configuration loads
  no such module, nobody does.
- **Fix:** in the server's configuration: load `libpipewire-module-access`.

## What to do

```
context.modules = [
    { name = libpipewire-module-access }
    # your other modules
]
```

PipeWire's standard `pipewire.conf` has it. The fault appears when you write a shorter file, or load the server as a
library.

**In a server of your own,** you can grant the permissions yourself: listen to the context's `check_access` event and
call `pw_impl_client_update_permissions`. Do that only if everyone who can reach the socket may use it.

Two things to know about `module-access` inside an app:

- For each client it looks at `/proc/<pid>/root` to recognise Flatpak. Android's SELinux refuses that, with a line in
  the log for every client.
- With the `access.socket` option, it crashed on a client inside the server's own process. Such a client has no socket
  name.

A server without a session manager, such as WirePlumber, also connects no streams: programs then connect but stay
silent.

## How to check

Run `PIPEWIRE_DEBUG=4 pw-cli info 0` against the server. It should print the server's properties at once. If it hangs,
look in the server's configuration for a module that grants access.

## Tested on

- PipeWire 1.6.2 inside xp on Android and on an x86-64 Linux computer, by 1 October 2026. With permissions granted,
  clients connected, and the SELinux lines were gone.
- The code was read again on 23 December 2026, in 1.6.2 only.

## References

- PipeWire:
  [`module-access.c`](https://gitlab.freedesktop.org/pipewire/pipewire/-/blob/1.6.2/src/modules/module-access.c),
  [`impl-client.c`](https://gitlab.freedesktop.org/pipewire/pipewire/-/blob/1.6.2/src/pipewire/impl-client.c)

**Also searched as:** `pw_context_connect` · access.legacy · `PW_PERM_ALL` · pipewire minimal config
