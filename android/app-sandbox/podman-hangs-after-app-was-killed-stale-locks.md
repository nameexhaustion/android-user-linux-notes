---
devices: [PKM110]
component: Files in /run and /dev/shm of a Linux environment inside an app
status: workaround-tested
---

# Every `podman` command hangs after the Android app was killed: old locks in `/dev/shm`

📱 OPPO PKM110 · Android 16 (ColorOS 16) · Dimensity 8350

- **Symptom:** after Android killed the app that runs the Linux environment, every `podman` command waits forever. Other
  services refuse to start because an old process number file or socket is still there.
- **Cause:** a computer empties `/run` and `/dev/shm` when it boots. A Linux environment inside an app never boots, so
  files from the last run stay. Here it was Podman's lock file.
- **Fix:** in the app that hosts the Linux environment: empty `/run` and `/dev/shm` when the app's process starts,
  before the first Linux program.
  - **Workarounds for users:** when no container runs, delete Podman's lock file.

## What to do

**As a user,** end what is left of Podman, then delete the lock:

```sh
pkill podman; pkill conmon
sudo rm -f /dev/shm/libpod_lock            # Podman as root
rm -f /dev/shm/libpod_rootless_lock_*      # Podman as an ordinary user
```

If containers existed before, run `podman system renumber` next, which gives them new locks (not tested here).

**In the host app:**

- Do it once for each start of the app's process, not each time a terminal opens. Programs may still be running then.
- Check first that no Linux program outlived the app.
- Keep the folder `/run/lock`, which programs expect, but empty it.
- If you emulate System V shared memory, semaphores and message queues, drop the old ones too.

## How to check

`ls -l /dev/shm /run` shows files older than the app's start.

## Details

Podman asks for locks that free themselves when their owner dies. Linux does that through `set_robust_list`, a system
call that [Android's filter refuses](programs-die-with-sigsys-bad-system-call.md). That would explain why the lock
stayed. It is a reading of the code, not something that was tested.

## Tested on

- Podman as root and as a user in xp, 12 October 2026. It worked again after the file was removed. With the fix, `/run`
  held only an empty `lock` folder after the next start.
- A `chroot` on a rooted phone has no boot of its own either. It wasn't tried.

## References

- Podman: [its lock names](https://github.com/containers/podman/blob/main/libpod/define/config.go) and
  [the locks themselves](https://github.com/containers/podman/blob/main/libpod/lock/shm/shm_lock.c)

**Also searched as:** `libpod_rootless_lock` · podman hangs · stale pid file
