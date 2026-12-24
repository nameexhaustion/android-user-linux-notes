---
devices: [CPH2343]
component: "Mesa Turnip on Qualcomm's kernel driver (KGSL), device nodes in a container"
status: workaround-tested
---

# Turnip: vkCreateSwapchainKHR fails with ErrorOutOfDeviceMemory in a chroot or container

📱 OPPO CPH2343 · Android 13 (ColorOS 13) · Snapdragon 695 · Adreno 619, Mesa Turnip

- **Symptom:** `vulkaninfo` lists the GPU, but a program fails to create its swapchain with
  `VK_ERROR_OUT_OF_DEVICE_MEMORY`. There is plenty of memory. `vkmark` only says "Segmentation fault".
- **Cause:** the container has the GPU's node but not `/dev/dma_heap/system` or `/dev/ion`. On Android's kernel, Turnip
  takes memory that it has to share, such as a window's images, from one of these.
- **Fix:** in the container or host app: pass on `/dev/dma_heap` and `/dev/ion`, whichever exists, beside
  `/dev/kgsl-3d0`.

## What to do

1. See which one the device has: `ls -l /dev/ion /dev/dma_heap`. The CPH2343, with kernel 5.4, has only `/dev/ion`.
   Turnip tries `/dev/dma_heap/system` first.
2. Make it visible inside the container under the same path, in the same way as `/dev/kgsl-3d0`.
3. Check that the program's user may open it.

## How to check

Turnip prints a warning when it finds neither: `Unable to open neither /dev/dma_heap/system nor /dev/ion`. With the node
in place, the warning goes away.

**`vkmark` hides the error.** It unloads its window plugin before it prints the plugin's exception, and crashes while
doing so. The real message is `vk::Device::createSwapchainKHR: ErrorOutOfDeviceMemory`. If another program crashes at
the same point, test the swapchain with a small program of your own.

## Tested on

- CPH2343, on 29 September 2026, with a development version of Mesa 26.3 and `vkmark` without a window
  (`--winsys headless`). With `/dev/ion` passed on, all four scenes ran.
- The `/dev/dma_heap` route was read in Turnip's source. It wasn't run on an Adreno device.

## References

- Mesa: [`tu_knl_kgsl.cc`](https://gitlab.freedesktop.org/mesa/mesa/-/blob/main/src/freedreno/vulkan/tu_knl_kgsl.cc),
  which opens both nodes. It was the same on 23 December 2026.

**Also searched as:** vkmark segmentation fault
