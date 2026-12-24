---
devices: [CPH2343]
component: Android Runtime (ART), signal state inherited through fork and exec
status: workaround-tested
---

# "Broken pipe" errors and private files from Linux programs started by an Android app

📱 OPPO CPH2343 · Android 13 (ColorOS 13) · Snapdragon 695 · Adreno 619

- **Symptom:** in a shell or Linux system started from an Android app, pipelines such as `yes | head -1`
  print "Broken pipe" errors. New files can be read only by their owner.
- **Cause:** the app's process ignores `SIGPIPE`, blocks `SIGQUIT` and `SIGUSR1`, and has the file mode
  mask 077. A program started with `fork()` and `exec()` inherits all of that.
- **Fix:** in the app: in the child, between `fork()` and `exec()`, set every signal back to its default,
  empty the signal mask and call `umask(022)`.

## What to do

In the child, before `execve()`:

1. For signals 1 to 64, except 9 (`SIGKILL`) and 19 (`SIGSTOP`), set the action to `SIG_DFL`. libc refuses a
   few numbers that it keeps for itself. Use the `rt_sigaction` system call for those.
2. Set an empty signal mask with `sigprocmask(SIG_SETMASK, …)`.
3. Call `umask(022)`.

Use only async-signal-safe functions here, because the app has other threads. If you start programs with
`ProcessBuilder`, do this in a small native launcher that then runs the real program.

## How to check

In the started shell:

```sh
grep -E 'Sig(Blk|Ign)' /proc/self/status
umask
```

`SigIgn` with bit `1000` set means that `SIGPIPE` is ignored. Both lines should be all zeros, and `umask`
should print `0022`.

## Details

`exec()` resets signal handlers, but keeps ignored signals ignored and blocked signals blocked. A shell can't
undo this for its commands: POSIX shells don't let a script reset a signal that was ignored when they
started. A program that waits for `SIGQUIT` or `SIGUSR1` never gets it while it is blocked.

## Tested on

- 📱 OPPO CPH2343, Android 13, 29 September 2026: the inherited state was seen there, and the reset has been
  in use since then.
- The "Broken pipe" message with an ignored `SIGPIPE` was also reproduced on ordinary Linux.

## References

- [signal(7)](https://man7.org/linux/man-pages/man7/signal.7.html), on what `execve()` keeps

**Also searched as:** umask 077
