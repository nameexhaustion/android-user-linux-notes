---
devices: [TB710FU]
component: Qualcomm's Vulkan driver, shader compiler
status: workaround-tested
---

# Qualcomm's driver rejects shaders with OpCopyLogical: "Shader compilation failed", VK_ERROR_UNKNOWN

▤ Lenovo TB710FU · Android 16 · Snapdragon 8 Gen 3 · Adreno 750, Qualcomm driver 512.762

- **Symptom:** `vkCreateComputePipelines` or `vkCreateGraphicsPipelines` returns `VK_ERROR_UNKNOWN`, and logcat has
  `AdrenoVK: Shader compilation failed for shaderType: 5`. Blender 5.0 with its Vulkan backend then crashed.
- **Cause:** the driver's compiler fails on the SPIR-V instruction `OpCopyLogical`. It exists since SPIR-V 1.4, and
  glslang writes it when a shader copies a struct between a buffer block and an ordinary variable.
- **Fix:** in the program: compile the shaders for SPIR-V 1.3 or older. In a driver layer: replace the instruction, as
  below.
  - **Workarounds for users:** use the Turnip driver instead, or switch the program to OpenGL.

## What to do

1. **In your own build,** choose an older SPIR-V version, for example `glslangValidator --target-env spirv1.3` or
   `glslc --target-spv=spv1.3`. The test here used SPIR-V 1.0. Your shader must not need anything newer.
2. **In a layer or wrapper,** rewrite each `OpCopyLogical` when the shader module is created. Take the source apart with
   `OpCompositeExtract`, member by member, and put the result together with `OpCompositeConstruct`. Repeat this for
   nested structs and arrays. xp does this, and `spirv-val` accepts the result.
3. Check the result of every pipeline creation. Blender went on with the missing pipelines and crashed when it used
   them.

## How to check

Compile one compute shader that copies a struct out of a storage buffer, once for SPIR-V 1.5 and once for 1.0. Here only
the 1.0 version gave a pipeline. Turnip accepted both.

`spirv-dis shader.spv | grep OpCopyLogical` shows whether a shader has the instruction.

## Tested on

- TB710FU, on 6 October 2026. With the rewrite, all of Blender's failing shaders compiled. Its Vulkan backend opened,
  the view turned, and an EEVEE render was right.
- ANGLE avoids SPIR-V 1.4 on Qualcomm's driver for the same instruction and calls 512.829 the first good version. That
  wasn't checked here.
- Zink isn't affected: it never writes this instruction.

## References

- ANGLE:
  [`vk_renderer.cpp`](https://chromium.googlesource.com/angle/angle/+/refs/heads/main/src/libANGLE/renderer/vulkan/vk_renderer.cpp),
  `supportsSPIRV14`, and its [issue 343218484](https://anglebug.com/343218484)
- Khronos: [`OpCopyLogical`](https://registry.khronos.org/SPIR-V/specs/unified1/SPIRV.html#OpCopyLogical)
