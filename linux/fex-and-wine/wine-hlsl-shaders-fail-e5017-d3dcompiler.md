---
devices: [YLE-W09]
component: Wine's built-in d3dcompiler_47 (vkd3d-shader)
status: workaround-tested
---

# A Windows program's shaders don't compile in Wine: E5017 "Double-to-integer conversion", "asdouble" is not defined

▤ Honor YLE-W09 · Snapdragon 8 Gen 5 · Adreno 829, Turnip and Qualcomm's driver

- **Symptom:** a Direct3D 11 program crashes or shows an error at the start. Wine's log has `E5017: Aborting due to not
  yet implemented feature: Double-to-integer conversion` or `E5005: Function "asdouble" is not defined`.
- **Cause:** the program compiles its shaders while it runs. Wine's own compiler doesn't know everything Microsoft's
  does.
- **Fix:** in vkd3d-shader: add the missing features.
  - **Workarounds for users:** use Microsoft's `d3dcompiler_47.dll` instead of Wine's.

## What to do

1. Look for `d3dcompiler_47.dll` in the program's own folder. Many programs ship it. Otherwise `winetricks
   d3dcompiler_47` installs it (not tested here).
2. Tell Wine to prefer it:

   ```sh
   WINEDLLOVERRIDES='d3dcompiler_47=n,b' wine program.exe
   ```

If you already set `WINEDLLOVERRIDES`, for DXVK say, separate the entries with a semicolon.

Programs that ship finished shaders don't need this. A newer DXVK doesn't help either: the failure comes before DXVK
gets the shader.

## How to check

Search Wine's output for `E5017` and `E5005`. A third message seen was `Prioritize between multiple compatible function
overloads`.

## Tested on

- Unigine Superposition 1.1 (x64) with Wine 11.21 for ARM64, FEX-2610 and DXVK, in xp, 6 November 2026. With Microsoft's
  DLL, its scene was drawn correctly on both drivers. On Qualcomm's driver the picture then stopped, for a reason that
  wasn't found.
- Ogre 14.6.3's tests failed with the "overloads" message, in Wine 11.21 and in Wine 10 for x86-64. With Microsoft's DLL
  they ran into [another fault](wine-arm64ec-crash-throwing-from-catch-block.md).
- Nothing here points to ARM or Android, but an ordinary computer wasn't tried.
- On 23 December 2026, vkd3d's main branch still had the "Double-to-integer" message and no `asdouble`.

## References

- vkd3d: [`hlsl.y`](https://gitlab.winehq.org/wine/vkd3d/-/blob/master/libs/vkd3d-shader/hlsl.y)
