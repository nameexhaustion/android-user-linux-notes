[Field guide](../../README.md) / [Linux](../README.md)

# FEX and Wine: x86 and Windows programs

FEX runs x86 Linux programs on ARM64, and Wine runs Windows programs.

| Symptom | Devices | Fix |
|---|---|---|
| ["Couldn't connect to FEXServer socket"](fex-programs-exit-at-start-fexserver-socket.md) | YLE-W09 | Build FEX without the abstract socket. Put a socket beside the server lock and keep the one in `/tmp` as a fallback. **Workarounds for users:** stop the other environment's x86 programs first |
| [x86 Discord or Slack can't find `libffmpeg.so`](fex-app-cannot-find-its-own-library-through-link.md) | YLE-W09 | In FEX: report the program's real path. **Workarounds for users:** start the program by its real path |
| [x86 Chrome fails and `ls /proc` is empty](fex-empty-proc-breaks-chrome-in-x86-rootfs.md) | TB710FU, PKM110 | In FEX: never take `/proc` from the x86 root filesystem. **Workarounds for users:** remove the empty folders there |
| [x86 Chrome fails with `VALIDATION_ERROR_MESSAGE_HEADER_UNKNOWN_METHOD`](fex-x86-chrome-starts-arm64-chrome.md) | PKM110 | In FEX: look `/proc/self/exe` up in the x86 root filesystem first. **Workarounds for users:** remove the ARM64 copy (not tried) |
| [x86 Chrome runs only with `--no-sandbox`](fex-x86-chrome-sandbox-needs-seccomp.md) | TB710FU | In FEX: keep the program's memory limits apart from FEX's own memory, and set `NeedsSeccomp` to 1 |
| [x86 Chrome takes half a minute to start](fex-x86-chrome-slow-start-multiblock.md) | TB710FU | In FEX's configuration: `"Multiblock": "0"`. Warm JavaScript is 20–30% slower |
| [x86 Electron apps get `VK_ERROR_INCOMPATIBLE_DRIVER`](fex-bundled-vulkan-loader-finds-no-driver.md) | PKM110 | In FEX: match the library by its file name |
| [x86 Discord or Parsec quits, loses screen sharing or has no sound](fex-x86-apps-missing-egl-pipewire-alsa-packages.md) | TB710FU | In the x86 root filesystem: install `libegl1`, PipeWire's modules, `pipewire-bin` and `pipewire-alsa` |
| [x86 apps show boxes instead of emoji and Chinese, Japanese or Korean text](fex-x86-apps-show-boxes-instead-of-emoji.md) | TB710FU | In the x86 root filesystem's fontconfig: read the ARM64 system's fonts through a new path |
| [Windows programs crash in `ucrtbase` on ARM64 Wine](wine-arm64ec-crash-throwing-from-catch-block.md) | YLE-W09 | None known for ARM64EC. **Workarounds for users:** use x86-64 Wine under FEX |
| [Wine: shaders fail with E5017 "Double-to-integer conversion" or "asdouble"](wine-hlsl-shaders-fail-e5017-d3dcompiler.md) | YLE-W09 | In vkd3d-shader: add the features. **Workarounds for users:** use Microsoft's `d3dcompiler_47.dll` |
| [ARM64 Wine can't start 32-bit programs: "could not load kernel32.dll, status c0000135"](wine-arm64-32-bit-programs-kernel32-c0000135.md) | PKM110, YLE-W09 | In the Wine package: name FEX's DLLs in `wine.inf` (not tested). **Workarounds for users:** set two registry keys and update the prefix |
| [x86-64 Wine under FEX crashes with every 32-bit program](fex-x86-wine-runs-no-32-bit-windows-programs.md) | PKM110, YLE-W09 | None known in FEX. **Workarounds for users:** use ARM64 Wine with FEX's DLLs |
| [x86-64 Wine under FEX doesn't start: `kernel32.dll` not found in `dosdevices/z:`](fex-x86-wine-kernel32-not-found-drive-z.md) | PKM110, YLE-W09 | In FEX: follow links into the x86 root file system (not tried). **Workarounds for users:** give Wine a second drive |
| [Wine opens no windows on Wayland: "Cannot create a window in which to draw!"](wine-wayland-cannot-create-window-libxkbregistry.md) | PKM110, YLE-W09 | In the Wine package: depend on `libxkbregistry`. **Workarounds for users:** install `libxkbregistry0` |
