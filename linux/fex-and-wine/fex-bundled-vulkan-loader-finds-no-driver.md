---
devices: [PKM110]
component: FEX's Vulkan forwarding, with apps that bundle libvulkan.so.1
status: workaround-tested
---

# x86 Electron apps get `VK_ERROR_INCOMPATIBLE_DRIVER` under FEX

📱 OPPO PKM110 · Android 16 (ColorOS 16) · Dimensity 8350

- **Symptom:** x86 Vulkan programs work under the FEX emulator, but Chrome, Discord and other Electron apps
  find no Vulkan driver.
- **Cause:** FEX can pass Vulkan calls to the ARM64 driver, but recognises `libvulkan.so.1` only at certain paths.
  These apps bring their own copy, which looks for an x86 driver that isn't there.
- **Fix:** in FEX: match a forwarded library by its file name in any folder, as well as by its path.

## What to do

The app folder often contains a version number and changes with each update, so a fixed list of paths doesn't
last. xp ships FEX with matching by name.

## How to check

`find /opt ~/.config -name libvulkan.so.1` shows the bundled copies. Chrome's is in `/opt/google/chrome`. If
`vkcube` works under FEX and the app doesn't, the bundled copy is the likely reason.

## Tested on

- FEX in xp, October 2026 (FEX-2610), with Discord and Chrome. The record gives the error and the change, but no
  separate before-and-after measurement.
- Later FEX versions were not checked.

**Also searched as:** thunk · ThunksDB.json
