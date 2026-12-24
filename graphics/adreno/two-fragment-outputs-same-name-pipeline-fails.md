---
devices: [TB710FU]
component: Qualcomm's Vulkan driver, names in SPIR-V
status: workaround-tested
---

# Pipeline creation fails on Qualcomm when two fragment shader outputs have the same name

▤ Lenovo TB710FU · Android 16 · Snapdragon 8 Gen 3 · Adreno 750, Qualcomm driver 512.762

- **Symptom:** a graphics pipeline fails with `VK_ERROR_UNKNOWN`, although the shader is valid. Firefox under Mesa Zink
  ran into it.
- **Cause:** the driver appears to use the names in the shader (`OpName`), which are only debug information in SPIR-V.
  Two outputs with one name make it fail.
- **Fix:** in the program or a driver layer: remove the names from the SPIR-V, or make them different.
  - **Workarounds for users:** use the Turnip driver instead.

## What to do

- **When you build shaders,** remove the debug information, for example with `spirv-opt --strip-debug`.
- **In a layer or wrapper,** drop every `OpName` and `OpMemberName` when the shader module is created. The shader's
  meaning doesn't depend on them. xp does this for all shaders on this driver.
- **In a shader generator,** watch dual-source blending. It needs two outputs at the same location, and Zink gives both
  the same name.

## How to check

`spirv-dis shader.spv | grep OpName` lists the names. If a failing shader has two equal ones on its outputs, strip them
and create the pipeline again.

Other shaders that fail with the same error:
[values that share a location](pipeline-vk-error-unknown-packed-varyings.md) and
[`OpCopyLogical`](opcopylogical-shader-compilation-failed.md).

## Tested on

- TB710FU, on 3 October 2026. Newer drivers weren't checked without the change.

## References

- Khronos: [`OpName`](https://registry.khronos.org/SPIR-V/specs/unified1/SPIRV.html#OpName), which "has no semantic
  impact"

**Also searched as:** WebRender
