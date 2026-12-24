---
component: Programs that start Xwayland with -displayfd
status: workaround-tested
---

# Xwayland exits right after it reports its display number (`-displayfd`)

Compositors and scripts that start Xwayland · device not recorded

- **Symptom:** Xwayland starts and sends its display number through the `-displayfd` pipe, then ends before any X11
  program can use it.
- **Cause:** it writes the number and the line break in two steps. If you close the pipe after the digits, the second
  write fails, and Xwayland treats that as a fatal error.
- **Fix:** in the program that starts Xwayland: read up to the line break before you close the pipe, or keep it open.

## What to do

1. Read from the pipe until you get `\n`. One `read` may return only the digits.
2. Close your end only after that, or keep it open as long as Xwayland runs. xp does the latter.

It depends on timing: a reader that is a little slower gets both parts at once and never sees the fault.

## How to check

Look at Xwayland's error output. According to its source, it ends with `Cannot write display number to fd <number>`.

## Details

The two writes are in `NotifyParentProcess` in the X server's `os/connection.c`. After the line break, the server closes the
pipe itself. The same code serves Xorg and Xvfb, but the fault was seen only with Xwayland.

## Tested on

- Xwayland started by xp's compositor, 6 October 2026. It no longer ended once the pipe stayed open. The Xwayland version and
  the exact message weren't recorded.
- Closing the pipe after the line break wasn't tried. That advice comes from the source.

## References

- X server: [`os/connection.c`](https://gitlab.freedesktop.org/xorg/xserver/-/blob/main/os/connection.c), read on 24 December 2026.

**Also searched as:** Xwayland dies at start
