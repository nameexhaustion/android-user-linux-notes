---
devices: [PKM110, YLE-W09]
component: Wine for ARM64 with FEX, setting up 32-bit programs
status: workaround-tested
---

# ARM64 Wine with FEX can't start 32-bit programs: "could not load kernel32.dll, status c0000135"

📱 OPPO PKM110 · Android 16 (ColorOS 16) · Dimensity 8350<br>
▤ Honor YLE-W09 · Android 16 (MagicOS 10) · Snapdragon 8 Gen 5

- **Symptom:** in a Wine you put together yourself with FEX's DLLs, 64-bit programs run, but every 32-bit one ends with
  `wine: could not load kernel32.dll, status c0000135`. The folder `drive_c/windows/syswow64` is empty.
- **Cause:** Wine fills that folder by running a 32-bit program while it creates the prefix. At that time its registry
  still names `xtajit.dll` as the x86 emulator. That file doesn't exist here, so the step fails.
- **Fix:** in the Wine package: name FEX's DLLs in `wine.inf` before the prefix is created (not tested).
  - **Workarounds for users:** set the two registry keys and let Wine update the prefix, as below.

## What to do

```sh
export WINEPREFIX="$HOME/.wine"
wineboot -i
wine reg add 'HKLM\Software\Microsoft\Wow64\amd64' /ve /d libarm64ecfex.dll /f
wine reg add 'HKLM\Software\Microsoft\Wow64\x86' /ve /d libwow64fex.dll /f
wineserver -w
rm "$WINEPREFIX/.update-timestamp"
wineboot -u
```

- **`wineserver -w` matters.** It waits until the registry is saved. Without it, the update still ran with the old
  value.
- **Deleting `.update-timestamp` matters too.** Otherwise `wineboot -u` sees nothing to do.

## How to check

```sh
ls "$WINEPREFIX/drive_c/windows/syswow64" | wc -l     # 888 here, 0 with the fault
```

While the prefix is created, `err:wow:load_64bit_module failed to load dll c0000135` is the sign.

The same error for `kernel32.dll` has another cause when x86-64 Wine runs under FEX:
[Wine can't find its own files through `Z:`](fex-x86-wine-kernel32-not-found-drive-z.md).

## Tested on

- Wine 11.21 (`arm64ec,aarch64,i386`) with FEX-2610's DLLs in xp, on both devices, 5 and 6 November 2026. 32-bit 7-Zip
  and `cmd` ran afterwards.
- Proton and other ready-made packages weren't tried.

## References

- Wine: [`wine.inf.in`](https://github.com/wine-mirror/wine/blob/master/loader/wine.inf.in), section
  `CurrentVersionWow64.ntarm64`, and
  [`get_cpu_dll_name`](https://github.com/wine-mirror/wine/blob/master/dlls/wow64/syscall.c)
