---
devices: [PKM110]
component: FEX, programs that restart themselves through /proc/self/exe
status: workaround-tested
---

# x86 Chrome fails with `VALIDATION_ERROR_MESSAGE_HEADER_UNKNOWN_METHOD` under FEX

📱 OPPO PKM110 · Android 16 (ColorOS 16) · Dimensity 8350

- **Symptom:** x86 Chrome starts under the FEX emulator, but its processes can't talk to each other. The log shows
  `VALIDATION_ERROR_MESSAGE_HEADER_UNKNOWN_METHOD` for `content.mojom.ChildProcess`.
- **Cause:** an ARM64 Chrome is installed at the same path. When x86 Chrome starts itself again, FEX runs the ARM64
  one, and the two don't understand each other's messages.
- **Fix:** in FEX: when a program runs `/proc/self/exe`, look its path up in the x86 root filesystem first.
  - **Workarounds for users:** if you need only one of the two, remove the ARM64 copy (not tried).

## What to do

If you need only one of the two, remove the ARM64 copy from the shared path, such as `/opt/google/chrome`. This
follows from the cause but wasn't tried. ARM64 Linux has had its own Chrome since July 2026, so for browsing you
may not need the x86 one at all.

Any x86 program that restarts itself can be affected if an ARM64 program sits at the same path.

## How to check

With x86 Chrome running, look at the command lines of its helper processes. x86 programs under FEX show up as
`FEX /path/program …`. A plain `/opt/google/chrome/chrome` is the ARM64 one.

## Tested on

- FEX-2610 with Chrome 155, in xp. With the change, x86 Chrome displayed pages in headless mode.
- Not tested on other ARM64 Linux systems or with later FEX versions.

## See also

[x86 Chrome fails and `ls /proc` is empty under FEX](fex-empty-proc-breaks-chrome-in-x86-rootfs.md)

**Also searched as:** mojo
