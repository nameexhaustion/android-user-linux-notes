---
devices: [YLE-W09]
component: FEX, FEXServer sockets
status: workaround-tested
---

# x86 programs exit at start: "Couldn't connect to FEXServer socket"

▤ Honor YLE-W09 · Snapdragon 8 Gen 5

- **Symptom:** under the FEX emulator, x86 programs quit about 5 seconds after starting, at times only on the
  first try. FEX prints "Couldn't connect to FEXServer socket after launching the process".
- **Cause:** a second Linux environment on the same machine already runs a FEXServer for the same user number.
  Both use one socket name that isn't tied to a folder, so they collide.
- **Fix:** build FEX without the abstract socket. Put a socket beside the server lock and keep the one in `/tmp` as a fallback.
  - **Workarounds for users:** stop the other environment's x86 programs and wait for its FEXServer to end.
- **Check the end of the message.** If "Couldn't connect to FEXServer socket" ends with a socket path and an
  error number, FEX may still retry. This can delay startup when [several programs start at once](#several-programs-started-at-once)
  (tested only on ARM64 Linux). The ending "after launching the process" means FEX gave up.
- **If the program quits,** a build with a socket only in `/tmp` can also give the final error
  [after `/tmp` was emptied](#after-tmp-was-emptied-or-in-a-sandbox-with-its-own-tmp).

## What to do

This needs two environments that share a network namespace. On Android, all apps do, so two apps that each run a
Linux system with user 1000 collide. A `chroot` shares the name with the system around it as well.

**In FEX,** give each environment its own data folder and `/tmp`. Have clients try the socket beside the lock
first, then the one in `/tmp`. Keep that fallback path the same whatever `XDG_RUNTIME_DIR` says, or programs
in the same environment can miss each other's server.

A network namespace of its own should also separate a container. That wasn't tested.

### After `/tmp` was emptied, or in a sandbox with its own `/tmp`

FEXServer keeps a lock in FEX's data folder. If its only socket is in `/tmp` and someone empties that folder while an x86
program is open, the lock is still held and the socket is gone. The next x86 program can't start a second server and can't
find the first. It gives up after about 5 seconds, until the old server ends. The same happens to a program that has a `/tmp` of its
own, for example through systemd's `PrivateTmp=`.

- **For users:** don't empty `/tmp` while an x86 program runs. If it has happened, close all x86 programs and start again. This
  follows from the cause and wasn't tested.
- **In FEX:** the tested FEX build also listens beside the lock. The socket in `/tmp` still serves older clients and works when
  the other path exceeds 107 bytes or its file system can't hold a socket.

On 24 December 2026, upstream FEX still had the abstract socket, which works independently of `/tmp`. An empty `/tmp` should matter only where
that name can't be reached, as in a sandbox with a network namespace of its own. That wasn't tested.

### Several programs started at once

If no server runs yet, each program starts one. Only one server gets the lock. Before that server starts listening,
a client can print the socket path and error number and wait a whole second before trying again. If a later attempt
connects, the program starts after a delay. The old build made up to five attempts. The updated xp build retries
every 10 ms for up to 5 seconds and reports errors only on the last attempt.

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

- On the Honor YLE-W09, two copies of xp running FEX-2610 collided over the abstract socket name.
- On an ARM64 Linux computer, xp's build of FEX-2612, 23 December 2026. Emptying `/tmp` prevented the next program
  from starting. With the change, it started. This test also ran in xp's Linux environment on that computer.
- On the same computer, 8 programs launched at once while the server was slow to listen. All 8 printed errors
  before the change and none did afterwards. The test ignored exit codes, so it didn't establish whether all 8
  started successfully. Neither this test nor the empty `/tmp` test ran on Android.
- On 24 December 2026, FEX's main branch still tried the abstract name first and `/tmp` second, and waited 1 second between
  attempts. This was read in the source, not run.

**Also searched as:** Parsec · rm -rf /tmp · FEXServer lock
