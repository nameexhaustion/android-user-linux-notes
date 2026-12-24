---
devices: [PKM110]
component: Android's app freezer and Linux's restart rules for stopped processes
status: workaround-tested
---

# epoll_wait returns EINTR without any signal after an Android app was in the background

📱 OPPO PKM110 · Android 16 (ColorOS 16) · Dimensity 8350 · Mali-G615

- **Symptom:** a program or background thread stops working after its app has been in the background for a
  while. A thread that treats every error from `epoll_wait` as fatal ends without a message, and whatever
  waits for it hangs.
- **Cause:** Android freezes the processes of background apps. When they continue, a few system calls return
  `EINTR` although no signal handler ran.
- **Fix:** in the program: call again when you get `EINTR`, even if it installs no signal handlers.

## What to do

```c
do
    n = epoll_wait(epfd, events, max, timeout);
while (n < 0 && errno == EINTR);
```

With a timeout, work out the time that remains before each new call.

The calls that Linux's manual lists as interrupted this way are:

- `epoll_wait` and `epoll_pwait`
- `semop` and `semtimedop`
- `sigtimedwait` and `sigwaitinfo`
- socket calls such as `recv` and `accept`, if the socket has a timeout (`SO_RCVTIMEO` or `SO_SNDTIMEO`)

`SA_RESTART` doesn't help, because no handler is involved. In a test, `ppoll`, `nanosleep`, `wait4` and reads
without a timeout continued by themselves.

## How to check

Try this on an ordinary Linux computer. Stopping and continuing your own program has the same effect:

```sh
kill -STOP <pid>; sleep 1; kill -CONT <pid>
```

To see whether Android has frozen an app's process, ask the kernel, not Android's own process list. On an Honor
phone Android said `isFrozen=false` while the kernel had the process frozen. Read `/proc/<pid>/cgroup` as the app's
own user (`adb shell run-as <package>` for a debug build):

- A line such as `5:freezer:/frozen` means frozen. An OPPO phone with Android 13 used this older freezer, and its
  other line, `0::/uid_…`, looked normal.
- Otherwise, take the path after `0::` and read `cgroup.events` in that folder under `/sys/fs/cgroup`. `frozen 1`
  means frozen.

On both phones, opening the app thawed it. On the OPPO phone, waking the screen didn't.

## Tested on

- 📱 OPPO PKM110, on 20 November 2026, with a helper thread of xp. The thread got `EINTR` from
  `epoll_pwait` after the app was unfrozen, and ended. With the retry it goes on.
- A program is only affected while it waits in one of the calls above.

## References

- [signal(7)](https://man7.org/linux/man-pages/man7/signal.7.html), "Interruption of system calls and
  library functions by stop signals".

**Also searched as:** errno 4 · Interrupted system call · cached apps freezer · SIGSTOP · SIGCONT
