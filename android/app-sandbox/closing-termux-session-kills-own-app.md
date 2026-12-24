---
component: "Termux terminal-emulator library, TerminalSession"
status: observed
---

# An app that uses Termux's terminal library kills itself when it closes a session

Android · apps built on Termux's terminal-emulator library

- **Symptom:** the app disappears when it closes a terminal session that was never shown on the screen. In xp, it
  would get SIGHUP and then, three seconds later, SIGKILL.
- **Cause:** a `TerminalSession` starts its shell only when a `TerminalView` first gives it a size. Until then
  `getPid()` returns 0, but `isRunning()` returns true. A signal sent to process 0 goes to the sender's whole process
  group, that is, to your app.
- **Fix:** in the app: check `getPid() > 0` before you send any signal to a session.

## What to do

```java
if (session.isRunning() && session.getPid() > 0) {
    Os.kill(session.getPid(), OsConstants.SIGHUP);
}
```

- A session with pid 0 has no shell. Drop your reference to it and remove it from your list. It never reports that it
  has finished, so don't wait for that.
- **Make the same check before you call the library's `finishIfRunning()`.** In version 0.118.0 it has the same fault:
  `isRunning()` only tests `mShellPid != -1`, and then it calls `Os.kill(mShellPid, SIGKILL)`.

## How to check

Create a session, don't attach it to a view, and log `getPid()` and `isRunning()`.

## Tested on

- Found in xp's code on 30 September 2026, with version 0.118 of the library. The commit doesn't say whether the app
  was seen to die. The device and a test after the change weren't recorded.

## References

- Termux: [TerminalSession.java](https://github.com/termux/termux-app/blob/v0.118.0/terminal-emulator/src/main/java/com/termux/terminal/TerminalSession.java#L234-L264) in 0.118.0

**Also searched as:** `kill(0`
