---
devices: [YLE-W09]
component: FEX, programs started through a symbolic link
status: workaround-tested
---

# x86 Discord or Slack can't find `libffmpeg.so` under FEX

▤ Honor YLE-W09 · Snapdragon 8 Gen 5

- **Symptom:** under the FEX emulator, an app quits with "libffmpeg.so: cannot open shared object file", although
  the file is in the app's folder.
- **Cause:** the app was started through a symbolic link, and FEX reports the link as the program's path. The
  app then looks for its libraries beside the link, not beside the program.
- **Fix:** in FEX: follow the link and report the program's real path.
  - **Workarounds for users:** start the program by its real path.

## What to do

**In FEX,** work out the program's path as a `chroot` would for links inside the x86 root filesystem. Outside it, when
FEX is given an open file, take the path from that file (`/proc/self/fd/N`) and not from the link, because an
updater may have changed the link since.

**As a user:**

```sh
FEX "$(readlink -f ~/.config/discord/Discord)"
```

Discord's launcher goes through such a link, so `/usr/bin/discord` can fail while the command above works.

## How to check

`readelf -d <program>` shows `$ORIGIN` in the library search path, meaning "the program's own folder". Compare a
start through the link with one by the real path.

## Details

Discord's link is relative and in the home folder: `~/.config/discord/Discord` leads to `app-1.0.174/Discord`.
A small program and library with the same layout gave these results:

| Start, outside the x86 root filesystem | Result |
|---|---|
| Relative link, started by another x86 program | library not found, exit 127 |
| Relative link, started directly with FEX | works |
| Absolute link, or the real path | works |

`RecoverGuestProgramFilename` in `Source/Common/Config.cpp` stops at a relative link. Slack failed in a second
way: `/usr/bin/slack` is a link inside the x86 root filesystem.

## Tested on

- FEX-2611 and FEX-2612 failed the same way. With the change to FEX, all 15 cases of the test passed, and
  Slack found its library.
- Discord itself hasn't been started again, neither with the changed FEX nor with the command above. That
  command rests on the test program's result for the real path.
- Everything ran in xp. Newer FEX versions were not checked.

**Also searched as:** `/proc/self/exe`
