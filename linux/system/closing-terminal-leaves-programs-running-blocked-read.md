---
devices: [TB336FU]
component: Linux pseudoterminals, a terminal app with a separate reader thread
status: workaround-tested
---

# Programs keep running after a terminal tab closes, because another thread is still reading the terminal

▤ Lenovo TB336FU · Android 15 (ZUI 17)

- **Symptom:** a terminal app closes a tab, but the programs in it get no `SIGHUP` and keep running.
- **Cause:** the kernel hangs up the programs only when the last reference to the terminal's master side is gone. A
  thread blocked in `read()` on it holds such a reference, even after another thread has called `close()`.
- **Fix:** in the terminal app: wake the reader and make it let go before you count on the hang-up.

## What to do

**If the reader is your own code,** have it wait in `poll()` on the master and on an `eventfd`, and read only when
there is data. To close, signal the `eventfd`, wait for the thread to end, and then close the master. This is the
usual design. It wasn't tested here.

**If you can't change the reader,** as with Termux's `terminal-emulator` library:

1. Get the terminal's name with `ptsname_r()` while the master is still open.
2. Open `/dev/null` and `dup2()` it over the master's descriptor. The reader's next `read()` then returns end of file.
3. Open the slave side with `O_RDWR | O_NOCTTY | O_NONBLOCK | O_CLOEXEC` and write one zero byte. That ends the
   blocked `read()`.
4. Close the slave, and every other copy of the master you hold.

Take care with these:

- **Check the descriptor first.** The reader may have closed it already, and the number may belong to another file.
  Compare the terminal number (`TIOCGPTN`) before the `dup2()`.
- **Output may be stopped,** for example with Ctrl+S. The write then fails with `EAGAIN`, although `poll()` can report
  the slave as writable. Clear `IXON` with `tcsetattr()` on the slave, and try again for up to half a second with
  short sleeps.
- **Never do the write in blocking mode.** A full or stopped terminal would hang the thread that closes the tab.

## How to check

Run `sleep 1000` in a tab and close the tab. `pgrep -a sleep` should no longer list it. A program started with `nohup`
or `setsid` may stay, as in any terminal.

## Tested on

- Termux's `terminal-emulator` 0.118.3 in xp, December 2026. Closing a tab ended its program.
- A small test program on 23 December 2026: after `close()` the child kept running, and with steps 1 to 4 it ended.
  Same result in three runs on an Android tablet (kernel 6.12.58) and one on Ubuntu 26.04.
- Automatic tests on a computer cover the hang-up. The case of stopped output was only compiled, not run.

**Also searched as:** pty · read blocked · POLLOUT EAGAIN
