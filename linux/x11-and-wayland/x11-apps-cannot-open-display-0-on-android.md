---
devices: [TB522FU]
component: X11 client library (libxcb) with Android's shared abstract sockets
status: workaround-tested
---

# X11 apps can't open display `:0` in a Linux environment on Android

▤ Lenovo TB522FU · Android 17 (ZUXOS 2.5) · Snapdragon 8 Elite

- **Symptom:** X11 programs that used to work say they can't open display `:0`. The X server's socket file and
  the authority file are both in place.
- **Cause:** another Android app runs an X server with the same display number. X11 programs try a shared name
  first, Android refuses it, and they never go on to your own server's socket file.
- **Fix:** in the environment that handles the programs' system calls: answer "connection refused" for this name.
  In libxcb: a [later change](https://gitlab.freedesktop.org/xorg/lib/libxcb/-/merge_requests/66) stops trying
  the shared name.
  - **Workarounds for users:** run your X server on another display number, such as `:7`.

## What to do

This concerns Linux environments inside an Android app, not an ordinary Linux PC. Android gives all apps one set
of "abstract" socket names, but can refuse connections from one app to another's.

**If you write the environment** and handle its system calls, answer "connection refused" where Android says
"permission denied" for this name. The X11 library then tries the socket file.

**If your environment starts the X server,** let it listen only on the socket file, not on the shared name.

**As a user,** start your X server with an unused number and set `DISPLAY` to match. `DISPLAY=unix/:0` doesn't
help, because the shared name is still tried first. An app that also supports Wayland can avoid X11: ChatGPT
opened with `--ozone-platform=wayland`.

## How to check

`cat /proc/net/unix` lists `@/tmp/.X11-unix/X0` although your own X server isn't running. You can also trace
`xdpyinfo`: one connection attempt fails with `EACCES`, and none to the file follows.

## Details

The other server was most likely the one in Lenovo's PC engine, which runs Xwayland as display `:0`. It had started
the evening before the programs failed. Android didn't allow matching the socket to its process.

| Address tried | Answer | What the X11 library does |
|---|---|---|
| Name held by another app | permission denied (`EACCES`) | gives up |
| Unused name (`:91`) | connection refused (`ECONNREFUSED`) | tries the socket file |

## Tested on

- `xdpyinfo` and ChatGPT's desktop app in xp. Turning the refusal into "connection refused" let both open.
- With an unused number, the library was seen going on to the socket file. No X server was run on another number.
- Other X servers on Android, such as Termux:X11, were not tested.

## References

- libxcb: [issue 93](https://gitlab.freedesktop.org/xorg/lib/libxcb/-/work_items/93) reports the same failure in a sandbox.
- libxcb: [merge request 66](https://gitlab.freedesktop.org/xorg/lib/libxcb/-/merge_requests/66), merged in September 2025, stops trying the shared name.
  Version 1.17.0 doesn't have it yet.

**Also searched as:** cannot open display · abstract socket · chroot
