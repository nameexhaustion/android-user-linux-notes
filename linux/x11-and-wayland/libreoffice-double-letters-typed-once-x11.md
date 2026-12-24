---
devices: [TB710FU]
component: Input tools and compositors that type into LibreOffice under X11
status: workaround-tested
---

# LibreOffice drops double letters from text that a tool types ("hello" becomes "helo")

▤ Lenovo TB710FU · Android 16 (ZUXOS 1.5) · LibreOffice 26.2 on Xwayland

- **Symptom:** an input method or a tool types a whole word at once into LibreOffice. A letter that comes twice in a row
  arrives once: `hello` becomes `helo`, `今天天气` becomes `今天气`. The missing letter is also missing from the saved
  file.
- **Cause:** the tool releases a key and presses it again in the same millisecond. LibreOffice's X11 interface takes that
  for a key held down, and drops it.
- **Fix:** in the tool or compositor: leave a short pause before the same key is pressed again.
  - **Workarounds for users:** start LibreOffice with its GTK interface on Wayland (`SAL_USE_VCLPLUGIN=gtk3`). The same
    kind of text arrived whole there.

## What to do

1. Remember the last key and when it was pressed.
2. If the next character needs the same key, wait 20 ms after that press. Other keys can follow at once.
3. For long texts, 20 ms per pair adds up: 26 seconds for 20,000 characters with many runs of spaces. A shorter way for a
   compositor: wait until Xwayland has read the release from its socket (`ioctl(fd, TIOCOUTQ, &n)` gives 0), then 2 ms
   more.

**A different time in the Wayland event doesn't help.** Xwayland ignores it and stamps each key with its own clock when it
reads the event.

## How to check

Type `hello` in one go into LibreOffice Writer, save, and read the text back. `xev` isn't a good test: it shows both
presses even with this fault.

## Details

LibreOffice looks at each key release. If the next event in the queue is a press of the same key with exactly the same
time, it ignores the release (`X11SalFrame::HandleKeyEvent`). The window and the modifiers must be the same too, and
the press must not have the `send_event` flag, which marks events from `XSendEvent`.

## Tested on

- ▤ Lenovo TB710FU, 8 October 2026: with the pause of 20 ms, `天天` and `hello` arrived whole.
- The shorter wait was tested on a computer with Xwayland 24.1.10 and a test program that makes the same check as
  LibreOffice, on 4 December 2026. It wasn't run with LibreOffice.
- `xdotool` and remote desktops may cause the same. They weren't tried.

## References

- LibreOffice: [salframe.cxx](https://github.com/LibreOffice/core/blob/master/vcl/unx/generic/window/salframe.cxx)

**Also searched as:** autorepeat
