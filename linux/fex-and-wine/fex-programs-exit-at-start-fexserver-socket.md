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
- **Also:** a FEX built that way shows the same error
  [after `/tmp` was emptied](#after-tmp-was-emptied-or-in-a-sandbox-with-its-own-tmp).

## What to do

This needs two environments that share a network namespace. On Android, all apps do, so two apps that each run a
Linux system with user 1000 collide. A `chroot` shares the name with the system around it as well.

**In FEX,** build it without the abstract socket. It then uses only the socket file in `/tmp`, which must be
separate for each environment. Always use `/tmp`, whatever `XDG_RUNTIME_DIR` says, or programs of the same
environment can miss each other's server. Better still, put a socket next to FEX's lock as well
([below](#after-tmp-was-emptied-or-in-a-sandbox-with-its-own-tmp)).

A network namespace of its own should also separate a container. That wasn't tested.

### After `/tmp` was emptied, or in a sandbox with its own `/tmp`

FEX's server keeps a lock in FEX's data folder, but its socket file is only in `/tmp`. If someone empties `/tmp` while an x86
program is open, the lock is still held and the socket is gone. The next x86 program can't start a second server and can't
find the first. It gives up after about 5 seconds, until the old server ends. The same happens to a program that has a `/tmp` of its
own, for example through systemd's `PrivateTmp=`.

- **For users:** don't empty `/tmp` while an x86 program runs. If it has happened, close all x86 programs and start again. This
  follows from the cause and wasn't tested.
- **In FEX:** the socket needs a place next to the lock, so that whoever finds the lock also finds the socket. `/tmp` is still
  needed as a second place, for paths over 107 bytes and for file systems that can't hold a socket.

FEX as published also has the abstract socket, which doesn't depend on `/tmp`. According to the source, it is affected only where
that name can't be reached, as in a sandbox with a network namespace of its own. That wasn't tested.

### Several programs started at once

If no server runs yet, each program starts one, and all but one of them end at the lock. A program that asks before the remaining
server listens prints the error and waits a whole second before it tries again, up to five times. It then starts normally, only
late. Trying again every 10 ms within the same 5 seconds removed the errors and the wait.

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
- An emptied `/tmp`, and 8 programs started at once with a server that was slow to listen: xp's build of FEX-2612 on an ARM64 Linux
  computer, 23 December 2026. Before the change, the first failed and all 8 printed errors. After it, neither happened. The emptied
  `/tmp` was also tried in xp's Linux environment there. It wasn't tried on an Android device.
- On 24 December 2026, FEX's main branch still tried the abstract name first and `/tmp` second, and waited 1 second between
  attempts. This was read in the source, not run.

**Also searched as:** Parsec · rm -rf /tmp · FEXServer lock
