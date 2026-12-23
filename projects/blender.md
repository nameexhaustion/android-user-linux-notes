[Field guide](../README.md) / [Projects](README.md)

# Blender: known faults

Blender for Linux. No fault in Blender itself is recorded: these lie in drivers. xp carries no patch for it.

## Floor grid

| Symptom | Devices | Fix |
|---|---|---|
| [No floor grid, Adreno 750](../graphics/adreno/blender-grid-missing-adreno-750.md) | TB710FU, TB522FU | In a layer above the driver: use an integer constant, and hide push descriptors. **Workarounds for users:** run Zink on the Turnip driver |
| [No floor grid, Adreno 829 and 830](../graphics/adreno/blender-grid-missing-adreno-829.md) | YLE-W09, TB522FU | In a layer above the driver: read the grid's flag once. **Workarounds for users:** use the Turnip driver instead (tested on Adreno 830), or draw on the CPU |

## Objects and light

| Symptom | Devices | Fix |
|---|---|---|
| [Solid view loses its objects](../graphics/adreno/blender-solid-objects-missing-glthread.md) | TB710FU | None known. **Workarounds for users:** start Blender with `mesa_glthread=false` |
| [EEVEE renders too dark](../graphics/adreno/blender-eevee-world-light-too-dark.md) | TB710FU, TB522FU | In a driver layer: repeat the comparison at each branch. **Workarounds for users:** use OpenGL on the Turnip driver, or a Qualcomm driver from 512.842 |
