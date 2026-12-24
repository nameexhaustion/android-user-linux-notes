---
component: Virtual keyboards that reuse keycodes for Unicode text, with X11 programs
status: workaround-tested
---

# Characters are swapped for later ones when Unicode text is typed into X11 apps under Xwayland

X11 programs on Xwayland · seen with `xev` and a test program

- **Symptom:** a tool types text such as Chinese into an X11 window. Some characters are missing, and later
  characters of the same text stand in their place.
- **Cause:** for characters that aren't on the keyboard, the tool puts them on a few spare keys, presses them,
  and reuses the keys. An X11 program looks up a key's character only when it handles the event, and by then the
  key may already carry the next character.
- **Fix:** in the tool or compositor: use many spare keys, and don't reuse one until the X11 program has had
  time to read it.

## What to do

1. **Take as many spare keycodes as you can,** all below 256. 32 were found in the US keymap.
2. **Reuse a key only after both:** 250 ms have passed since its press, and the window has drawn since then.
3. **For a window that doesn't draw,** go on after one second.
4. **Keep the order.** Hold back everything that comes after a waiting character, including Backspace and
   Return.

Time alone isn't enough: on a hot, slow tablet a program that was more than 250 ms behind still read the wrong
characters.

Wayland programs don't need this. They receive the new keymap in order with the keys.

## How to check

Type 20 different Chinese characters at once into `xev`. With 16 spare keys reused immediately, the first 4
characters arrived as the last 4.

## Details

The wait costs time. A paste of 3,328 characters with 90 different ones took 44 to 48 seconds, about 15 ms per
character.

## Tested on

- Xwayland on a computer, October 2026: a burst of 20 characters arrives in order after the change.
- 📱 OPPO CPH2343 · Android 13: a single `é` from Gboard reached `uxterm` and a Tk program.
- ▤ Lenovo TB710FU · Android 16: a sentence of 14 Chinese characters from Gboard reached LibreOffice complete.
  That is too short to reuse a key.
- Other tools that use temporary keymaps, such as `wtype`, weren't tested.
- [LibreOffice drops double letters](libreoffice-double-letters-typed-once-x11.md) from text that a tool types.

**Also searched as:** MappingNotify · keysym · spare keycode · xdotool type · CJK · Unicode typing
