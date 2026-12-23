[Field guide](../README.md) / [Projects](README.md)

# Wine and DXVK: known faults

ARM64 Wine, and x86-64 Wine under FEX. Cause not known for the first two. xp carries no patch for it.

## In Wine, DXVK or the driver under them

| Symptom | Devices | Fix |
|---|---|---|
| [Windows programs crash in `ucrtbase` on ARM64 Wine](../linux/fex-and-wine/wine-arm64ec-crash-throwing-from-catch-block.md) | YLE-W09 | None known for ARM64EC. **Workarounds for users:** use x86-64 Wine under FEX |
| ["DXVK: No adapters found": Windows games don't start](../graphics/xclipse/dxvk-no-adapters-found-bc-textures.md) | SM-S731B, PKM110 | None known in DXVK. **Workarounds for users:** on the Mali phone, use WineD3D |

## In the program that hosts Wine

| Symptom | Devices | Fix |
|---|---|---|
| [Wine says "noexec filesystem?" at start](../android/app-sandbox/wine-noexec-filesystem-mprotect-eacces.md) | PKM110, YLE-W09 | In Wine or the host app: keep the code in anonymous memory |
