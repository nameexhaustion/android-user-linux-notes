---
devices: [YLE-W09]
component: Electron, file descriptors inherited by child processes
status: observed
---

# Programs started by an Electron app keep its old window buffers in memory

▤ Honor YLE-W09 · Snapdragon 8 Gen 5 · Adreno 829

- **Symptom:** graphics memory stays in use after an Electron app has closed or resized its windows. The memory
  belongs to programs the app started, such as command-line tools.
- **Cause:** Electron leaves its window buffers open to child processes (without `O_CLOEXEC`). Each child
  inherits the buffers that exist when it starts, and holds them until it exits.
- **Fix:** in Electron: mark these descriptors close-on-exec. This follows from the cause and wasn't tried.
  - **Workarounds for users:** quit the long-running child programs to free the memory.

## What to do

- **App developers:** start long-running children through a small helper that closes every inherited
  descriptor above 2 before running the program.
- **On systems that control program start:** the buffers can be dropped there. xp closes inherited graphics
  buffers when a program starts. A program that deliberately passes such a buffer to a child then needs an
  exception.
- **Workarounds for users:** restart the sessions or tools that the app started, not only its window.

## How to check

List the descriptors of a child process, not of the app:

```sh
ls -l /proc/<child pid>/fd | grep dmabuf
```

A command-line tool has no reason to hold any.

## Details

With Claude Desktop, 199 MB of buffers were held by nothing except the command-line sessions it had started
and the small wrapper above each one. Every session held three window-sized buffers of 21 to 25 MB, those in
use at the moment it started.

## Tested on

- Claude Desktop, an Electron app, in xp on the tablet. xp passes the close-on-exec flags through unchanged,
  so desktop Linux should show the same, but that wasn't tested. Neither were other Electron apps.
- xp's fix passed with a test program. It hasn't been checked with Claude Desktop itself.
- No upstream report is known.

## References

- Ghostty: [issue 15567](https://github.com/ghostty-org/ghostty/issues/15567) describes the same leak in a GTK terminal on NVIDIA.

**Also searched as:** file descriptor leak
