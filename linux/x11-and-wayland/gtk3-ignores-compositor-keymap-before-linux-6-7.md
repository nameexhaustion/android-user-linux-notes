---
devices: [CPH2343]
component: Wayland compositors that write-seal the keymap, on Linux before 6.7
status: workaround-tested
---

# GTK3 apps ignore a Wayland compositor's keymap on kernels before 6.7

📱 OPPO CPH2343 · Android 13 (ColorOS 13) · Linux 5.4

- **Symptom:** in GTK3 apps, keys that only the compositor's keymap defines type nothing. Plain ASCII
  still works, and no error appears.
- **Cause:** the compositor sealed its keymap file against writing. Before Linux 6.7, that seal also
  refuses the read-only shared mapping GTK3 uses, so GTK3 silently falls back to its own keymap.
- **Fix:** in the compositor: seal only the file's size.
  - **Workarounds for users:** use Linux 6.7 or later.

## What to do

This matters to people who write compositors, or who run a new one on an old kernel, as on many Android
phones. When creating the keymap's `memfd`, add `F_SEAL_SHRINK` and `F_SEAL_GROW` but not
`F_SEAL_WRITE`. The size seals still stop one client from making another crash by truncating the file.

A client could then write to the shared file, so give each keyboard object its own copy.

## How to check

Compare a GTK3 app with a client that maps the keymap `MAP_PRIVATE`, such as `weston-eventdemo`. If only
the GTK3 app misses the extra keys, look at the seals.

## Tested on

- xfce4-terminal (GTK3) in xp, which has its own compositor. The missing keys were ones it adds for
  characters outside the US layout.
- After the change, `x€π✓y` typed into the terminal arrived as the right UTF-8 bytes.
- A desktop compositor on an old kernel was not tested.

## References

- Linux: [commit 158978945f31](https://git.kernel.org/linus/158978945f3173b8c1a88f8c5684a629736a57ac), in 6.7, allows the read-only mapping.

**Also searched as:** `MAP_SHARED` · `wl_keyboard` · xkb
