---
devices: [PKM110, YLE-W09]
component: FEX's x86 root file system and Wine's drive Z
status: workaround-tested
---

# x86-64 Wine under FEX doesn't start: `kernel32.dll` not found in `dosdevices/z:`

📱 OPPO PKM110 · Android 16 (ColorOS 16) · Dimensity 8350<br>
▤ Honor YLE-W09 · Android 16 (MagicOS 10) · Snapdragon 8 Gen 5

- **Symptom:** Wine is installed in FEX's x86 root file system. It stops with `wine: could not load kernel32.dll, status
  c0000135`. The log says that `kernel32.dll` wasn't found in `…/dosdevices/z:`.
- **Cause:** Wine opens its own files through its drive `Z:`, a link to `/`. FEX looks into the x86 root file system
  only for paths that begin there by name. Through the link, the search ends up in the ARM64 system, where Wine isn't
  installed.
- **Fix:** in FEX: follow such links into the x86 root file system (not tried).
  - **Workarounds for users:** give Wine a second drive that points straight into the x86 root file system.

## What to do

Replace `/path/to/rootfs` with the folder of your x86 root file system. It has to be an unpacked folder, not an image:

```sh
mkdir -p ~/.wine/dosdevices
ln -s /path/to/rootfs/usr ~/.wine/dosdevices/y:
```

Wine then finds its files on `Y:`.

Or make the paths exist in the ARM64 system, with links from `/usr/lib/x86_64-linux-gnu/wine` and `/usr/share/wine` to
the same folders in the x86 root file system.

Setting `WINEDLLPATH` isn't enough. Wine then loads its DLLs but doesn't find `wine.inf`.

Other files that exist only in the x86 root file system stay invisible through `Z:`, its fonts for example.

## How to check

Test whether the file is missing in the ARM64 system and present in the x86 one:

```sh
ls /usr/lib/x86_64-linux-gnu/wine/x86_64-windows/kernel32.dll
ls /path/to/rootfs/usr/lib/x86_64-linux-gnu/wine/x86_64-windows/kernel32.dll
```

## Tested on

- Ubuntu's Wine 10.0 for x86-64 under FEX-2610, in xp, 5 November 2026. The extra drive was used on the PKM110, the
  links on the YLE-W09.
- xp's FEX carries patches. An unmodified FEX wasn't tried.

## See also

[x86 apps can't find their own library when started through a link](fex-app-cannot-find-its-own-library-through-link.md)
