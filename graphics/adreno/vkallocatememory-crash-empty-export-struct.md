---
devices: [TB710FU]
component: "Qualcomm Vulkan driver, VkExportMemoryAllocateInfo"
status: reproduced
---

# Qualcomm's Vulkan driver crashes in vkAllocateMemory when an export struct names no handle type

▤ Lenovo TB710FU · Android 16 · Snapdragon 8 Gen 3 · Adreno 750 · Qualcomm's driver

- **Symptom:** a program dies with a segmentation fault inside `vulkan.adreno.so`. Discord's drawing process ended
  with exit code 11 when a screen share began.
- **Cause:** the allocation has both a `VkMemoryDedicatedAllocateInfo` and a `VkExportMemoryAllocateInfo` whose
  `handleTypes` is 0. The driver handles either one alone, but not both together.
- **Fix:** in the program or Vulkan layer: leave `VkExportMemoryAllocateInfo` out of the `pNext` chain when there is
  nothing to export.

## What to do

This mostly concerns layers and wrappers that change another program's calls. A typical path to it: the program asks to
export a dma-buf, the driver can't do that, and the layer clears the flag but leaves the struct.

1. After you have removed the unsupported bits from `handleTypes`, check whether any are left.
2. If none are, unlink the struct from the chain.
3. The memory then can't be exported. `vkGetMemoryFdKHR` has to report failure, and the program needs another way to
   share the picture.

## How to check

Allocate memory for a linear `VK_FORMAT_R8G8B8A8_UNORM` image four times: with neither struct, with each alone, and
with both. Run each case in a process of its own. Only the last one crashes.

## Tested on

- TB710FU, on 15 October 2026, with a small test program and with Discord in xp.
- Other Adreno models and driver versions weren't tried.

**Also searched as:** SIGSEGV
