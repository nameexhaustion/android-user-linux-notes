---
devices: [YLE-W09]
component: FEX, FEXServer's abstract socket
status: workaround-tested
---

# x86 programs exit at start: "Couldn't connect to FEXServer socket"

▤ Honor YLE-W09 · Snapdragon 8 Gen 5

- **Symptom:** under the FEX emulator, x86 programs quit about 5 seconds after starting, at times only on the
  first try. FEX prints "Couldn't connect to FEXServer socket after launching the process".
- **Cause:** a second Linux environment on the same machine already runs a FEXServer for the same user number.
  Both use one socket name that isn't tied to a folder, so they collide.
- **Fix:** in FEX: build it without the abstract socket, so that it uses only the socket file in `/tmp`.
  - **Workarounds for users:** stop the other environment's x86 programs and wait for its FEXServer to end.

## What to do

This needs two environments that share a network namespace. On Android, all apps do, so two apps that each run a
Linux system with user 1000 collide. A `chroot` shares the name with the system around it as well.

**In FEX,** build it without the abstract socket. It then uses only the socket file in `/tmp`, which must be
separate for each environment. Always use `/tmp`, whatever `XDG_RUNTIME_DIR` says, or programs of the same
environment can miss each other's server.

A network namespace of its own should also separate a container. That wasn't tested.

### apt in a chroot

To run x86 `apt` or `dpkg` inside a `chroot` of the x86 root filesystem, you don't need to rebuild FEX. Give the `chroot` a server
socket of its own:

```sh
export FEX_SERVERSOCKETPATH=my-chroot.FEXServer.Socket
chroot <x86-root> /usr/bin/apt-get update
```

Set the variable *before* `chroot`. Inside, even `env` is an x86 program and would already look for a server. The `chroot` also needs
`/proc`, `/sys`, `/dev`, `/run` and `/tmp` mounted, and FEX able to start in it. If `apt` can't switch to its download user, add
`APT::Sandbox::User "root";` to its configuration.

xp installs x86 packages this way (15 October 2026). Whether the variable also separates two apps wasn't tested.

## How to check

```sh
grep FEXServer /proc/net/unix
```

`@1000.FEXServer.Socket` while you run no x86 program means that somebody else holds the name.

## Details

FEX tries the abstract name `@<user>.FEXServer.Socket` first. If another Android app holds it, connecting is
refused (`EACCES`). FEX then starts its own server, which can't take the name (`EADDRINUSE`). With
the socket file only, x86 programs started in 34 to 49 ms while the other environment's server was running.

## Tested on

- FEX-2610 in two copies of xp. The change is in xp's own FEX build.
- Later FEX versions were not checked for a fix.
