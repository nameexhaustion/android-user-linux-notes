---
devices: [TB522FU]
component: "X11 clipboard bridges in Wayland compositors and remote desktops"
status: observed
---

# Ctrl+V pastes nothing in an X11 app, although the clipboard has an owner

▤ Lenovo TB522FU · Linux apps in xp through Xwayland

- **Symptom:** pasting does nothing in an Electron or other X11 app. The same text pastes in programs that don't use
  X11.
- **Cause:** a clipboard bridge owns the X11 clipboard but refuses to say which formats it has. Probably, a late notice
  about an earlier change of owner made it think that it had lost the clipboard, just after it had taken it again. The
  order of events wasn't recorded.
- **Fix:** in the bridge: ignore ownership notices that are older than your last claim. Covered by an automated test,
  not tested on the tablet.
  - **Workarounds for users:** copy the text again.

## What to do

For compositors, clipboard managers and remote desktops that offer another clipboard to X11 programs:

1. When you call `SetSelectionOwner`, to claim or to release, keep the sequence number of that request.
2. When `SelectionClear` or an XFixes notice arrives, compare its sequence number. If it is lower, ignore the notice.
3. If it is equal, accept it. Another program can take the clipboard before your next request.
4. Compare full numbers. The number in the event has only 16 bits and wraps around; most libraries extend it.

## How to check

```sh
xclip -selection clipboard -o -target TARGETS
```

With this fault, it reports that the target isn't available, although `XGetSelectionOwner` names an owner. After
you copy again, it lists formats such as `UTF8_STRING`.

## Tested on

- Seen once, on 14 December 2026. Copying the same item again cured it.
- With the change, ordinary copying and pasting passed a test with Xwayland 24.1.10 on a Linux computer. The late
  notice itself was only simulated in a unit test.

## See also

- [Text copied in a GTK 3 app is lost](gtk3-copied-text-lost-broken-pipe.md)

**Also searched as:** XFixesSelectionNotify · selection owner
