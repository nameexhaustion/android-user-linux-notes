---
component: Wayland compositors and virtual keyboards that type long text as key events
status: reproduced
---

# An app quits when a long text is typed or pasted into it as key events on Wayland

Wayland · seen with Claude Desktop (Electron)

- **Symptom:** a remote desktop, clipboard tool or on-screen keyboard "types" a few thousand characters into an
  app, and the app closes.
- **Cause:** each character takes two to four events. If the app is busy, they pile up. A Wayland server cuts
  off a client whose unread data no longer fits its buffer, and most apps exit when that happens. The limit can
  be as low as 4 KiB on top of the socket's own.
- **Fix:** in the compositor: raise the buffer limit, and send text only as fast as the app reads it.

## What to do

1. **Raise the limit** to about 1 MiB per client. In Rust's `wayland-backend` that is
   `set_default_max_buffer_size`, whose default is 4 KiB.
2. **Send in pieces:** 128 characters, then 4 ms of pause.
3. **Stop while the app is behind.** Ask the client's socket how much is unread with `ioctl(fd, TIOCOUTQ, &n)`
   and wait while it is over 64 KiB.
4. **Count a new keymap as 16 characters.** Every keyboard object of every client receives it.
5. **Use `commit_string` where you can.** With a text-input-v3 field active, send the text in strings of at most
   4,000 bytes. One message above 4,096 bytes also ends the connection.
   **End each string before a new line,** and send the new line as a key. Claude Desktop (Electron) dropped everything from
   the first new line to the end of the string.
6. **Drop the rest** when the keyboard focus moves to another window.

**Two traps with pasted text:**

- A chat app sends the message at each Return. Type a new line as Shift+Return.
- A Tab moves the focus, and the rest of the text goes into another field. Type spaces instead.

**X11 apps need another brake.** Xwayland reads its socket at once and queues the events for the app, so the
unread count stays at zero. Wait until the window has drawn after each piece, with a time limit for windows that
don't draw.

## How to check

On an ordinary Linux computer, stop a test client with `kill -STOP`, type 60,000 characters at it, and continue it with `kill -CONT` after a
second or two. It should receive everything.

## Tested on

- xp's compositor with a test client that pauses for 1.5 seconds and then receives 60,000 characters, October
  2026. Before the change it was cut off.
- For X11, one long paste into a slow test program on Xwayland 24.1.10 went from a single redraw in 97 seconds
  to a redraw at least every 0.21 seconds.
- Neither was tried with real apps on a device after the change.
- The text lost after a new line was seen in Claude Desktop, November 2026. Splitting at new lines was tested only with a
  test client. Chrome itself wasn't checked.

**Also searched as:** client disconnected · paste as keystrokes · virtual keyboard
