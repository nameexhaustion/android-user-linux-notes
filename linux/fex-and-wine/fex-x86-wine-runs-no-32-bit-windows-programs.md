---
devices: [PKM110, YLE-W09]
component: FEX with x86-64 Wine's 32-bit mode (WoW64)
status: workaround-tested
---

# x86-64 Wine under FEX crashes with every 32-bit Windows program

📱 OPPO PKM110 · Android 16 (ColorOS 16) · Dimensity 8350<br>
▤ Honor YLE-W09 · Android 16 (MagicOS 10) · Snapdragon 8 Gen 5

- **Symptom:** 64-bit Windows programs run. A 32-bit one ends with "Segmentation fault" right after `starting … in
  experimental wow64 mode`. FEX's log says `Trying to execute 32-bit syscall from a 64-bit process`.
- **Cause:** this Wine runs 32-bit Windows code inside a 64-bit Linux process. FEX emulates either a 32-bit or a 64-bit
  Linux process, not a mix.
- **Fix:** none known in FEX for this setup.
  - **Workarounds for users:** use Wine built for ARM64 with FEX's Windows DLLs. It runs 32-bit programs.

## What to do

ARM64 Wine emulates only the Windows program and runs Wine itself natively. It needs a build with `arm64ec`, `aarch64`
and `i386`, and FEX's `libarm64ecfex.dll` and `libwow64fex.dll`. If its 32-bit programs fail too, see ["could not load
kernel32.dll"](wine-arm64-32-bit-programs-kernel32-c0000135.md).

Check older software before you blame Wine: a 64-bit program often comes with a 32-bit installer. Unpacking the
installer with 7-Zip may get you further.

## How to check

`file program.exe` says `PE32` for a 32-bit program and `PE32+` for a 64-bit one. To see FEX's message:

```sh
FEX_SILENTLOG=0 FEX_OUTPUTLOG=stderr wine program.exe
```

An empty `drive_c/windows/syswow64` in the Wine prefix comes from the same fault. Wine fills it with a 32-bit program.

## Tested on

- Ubuntu's Wine 10.0 for x86-64 under FEX-2610 in xp, 5 November 2026, with 32-bit 7-Zip and `cmd`. ARM64 Wine 11.21 ran
  32-bit 7-Zip on the same devices.
- An x86 Wine with separate 32-bit Linux libraries, the older way, wasn't tried.
