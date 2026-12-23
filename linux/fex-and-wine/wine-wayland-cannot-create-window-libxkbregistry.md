---
devices: [PKM110, YLE-W09]
component: Wine's Wayland driver without libxkbregistry
status: workaround-tested
---

# "Cannot create a window in which to draw!": Wine opens no windows on Wayland

📱 OPPO PKM110 · Android 16 (ColorOS 16) · Dimensity 8350<br>
▤ Honor YLE-W09 · Android 16 (MagicOS 10) · Snapdragon 8 Gen 5

- **Symptom:** with Wine's Wayland driver, no window opens. Wine's log has `nodrv_CreateWindow`. `vkcube.exe` says
  `Cannot create a window in which to draw!`.
- **Cause:** the driver, `winewayland.so`, needs the library `libxkbregistry.so.0`. A Wine that wasn't installed through
  the distribution's packages doesn't bring it in.
- **Fix:** in the Wine package: depend on the library.
  - **Workarounds for users:** install it with `sudo apt install libxkbregistry0` on Debian or Ubuntu.

## How to check

The line that gives it away comes earlier in the log:

```text
load_builtin_unixlib failed to load ".../winewayland.so": libxkbregistry.so.0
```

`ldd` on `winewayland.so` lists any other missing library. `nodrv_CreateWindow` alone only says that Wine has no working
display driver. `DISPLAY` or `WAYLAND_DISPLAY` may simply not be set.

## Tested on

- Wine 11.21 for ARM64, built from source, in xp with Ubuntu 26.04, 5 and 6 November 2026. `winecfg` and `vkcube.exe`
  opened after the installation. Nothing about it is specific to Android.
