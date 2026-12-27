[Field guide](../../README.md) / [Graphics](../README.md)

# Adreno: faults on Qualcomm's GPUs

Two drivers run on Adreno: Qualcomm's own and Mesa's Turnip. Most of these faults belong to Qualcomm's, so trying Turnip is
a quick first test.

## Blender

| Symptom | Devices | Fix |
|---|---|---|
| [No floor grid, Adreno 750](blender-grid-missing-adreno-750.md) | TB710FU, TB522FU | In a layer above the driver: use an integer constant, and hide push descriptors. **Workarounds for users:** run Zink on the Turnip driver |
| [No floor grid, Adreno 829 and 830](blender-grid-missing-adreno-829.md) | YLE-W09, TB522FU | In a layer above the driver: read the grid's flag once. **Workarounds for users:** use the Turnip driver instead (tested on Adreno 830), or draw on the CPU |
| [Solid view loses its objects](blender-solid-objects-missing-glthread.md) | TB710FU | None known. **Workarounds for users:** start Blender with `mesa_glthread=false` |
| [EEVEE renders too dark](blender-eevee-world-light-too-dark.md) | TB710FU, TB522FU | In a driver layer: repeat the comparison at each branch. **Workarounds for users:** use OpenGL on the Turnip driver, or Cycles |

## Browsers

| Symptom | Devices | Fix |
|---|---|---|
| [Chrome's share picker keeps flashing back after it closes](chrome-share-picker-keeps-flashing-back.md) | TB710FU | In the driver layer: keep the buffer alive while any process holds it |
| [Chrome turns black and Firefox video turns green](chrome-black-firefox-green-video-no-dma-buf-import.md) | TB710FU | In a driver layer: import frames as `AHardwareBuffer`. **Workarounds for users:** use the Turnip driver instead |
| [Flatpak Firefox opens a black window](firefox-flatpak-black-window-sandbox-recvmsg.md) | YLE-W09 | In the sandbox: allow `recvmsg` for the driver. **Workarounds for users:** use the Turnip driver instead |
| [Firefox tiles flash solid or show old content](firefox-stale-tiles-zink-norp.md) | TB710FU | In Zink: ignore depth and stencil invalidation. **Workarounds for users:** remove `norp` from `ZINK_DEBUG` |
| [White rectangles cover the sidebar of Firefox's settings, on Turnip](firefox-settings-sidebar-white-rectangles-turnip.md) | Adreno, model not recorded | None known. **Workarounds for users:** start Firefox with `TU_DEBUG=nolrz` |
| [The whole phone restarts during a 10-bit or HDR video in Chrome for Linux](chrome-hdr-video-restarts-phone-adreno-619.md) | CPH2343 | In Turnip: clear old compression flags. **Workarounds for users:** play 8-bit video, or turn off Chrome's GPU use |
| [A program crashes in `vkAllocateMemory` when a screen share begins](vkallocatememory-crash-empty-export-struct.md) | TB710FU | In the program or layer: leave out an export struct without handle types |
| [Chrome's window is scrambled](chrome-scrambled-ahardwarebuffer-opaque-fd.md) | TB710FU | In the driver layer: name only the `AHardwareBuffer` handle type. **Workarounds for users:** use another driver, such as Turnip |
| [Firefox is black or its icons are garbled, driver 512.762](firefox-black-garbled-extended-dynamic-state.md) | TB710FU, YLE-W09, TB522FU | In Zink or a layer: hide `VK_EXT_extended_dynamic_state`. **Workarounds for users:** use the Turnip driver instead |

## Shaders

| Symptom | Devices | Fix |
|---|---|---|
| [An AGSL float gives the wrong result for a pixel but passes a test with a uniform](agsl-float-sampled-pixels.md) | TB522FU | Divide before multiplying and test with an image |
| [<code>a &#124;&#124; !b</code> gives the wrong result, driver 512.800](shader-or-not-wrong-result-512-800.md) | TB522FU | In the shader: write `!(!a && b)`. **Workarounds for users:** use the Turnip driver instead |
| [Clip planes have no effect under Zink](clip-planes-ignored-standalone-clipdistance.md) | TB522FU, YLE-W09 | In a driver layer: put the outputs into one block. **Workarounds for users:** use the Turnip driver instead |
| [Shaders with `OpCopyLogical` don't compile, driver 512.762](opcopylogical-shader-compilation-failed.md) | TB710FU | In the program: compile for SPIR-V 1.3 or older. **Workarounds for users:** use the Turnip driver instead |
| [Pipelines fail with `VK_ERROR_UNKNOWN` when shader values share a location](pipeline-vk-error-unknown-packed-varyings.md) | TB710FU, YLE-W09 | In the shaders or a layer: pass one whole `vec4` per location. **Workarounds for users:** use the Turnip driver instead |
| [Pipelines fail when two fragment shader outputs have the same name](two-fragment-outputs-same-name-pipeline-fails.md) | TB710FU | In the program or a layer: remove the names from the SPIR-V. **Workarounds for users:** use the Turnip driver instead |

## OpenCL

| Symptom | Devices | Fix |
|---|---|---|
| [`ocl-icd` skips Qualcomm's OpenCL library](opencl-icd-qualcomm-library-skipped.md) | YLE-W09, CPH2343 | In the package: put an ICD between the two that wraps every object |

Some faults seen on Adreno are [Mesa's](../mesa/README.md), such as black triangles in Chrome or repeated parts of a window.
