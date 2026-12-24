---
devices: [LDY-AN00]
component: Arm's Vulkan driver r54p1, loaded without Android's Vulkan loader
status: workaround-tested
---

# GPU process crashes at once on Mali r54p1 when the driver is loaded without Android's Vulkan loader

📱 Honor LDY-AN00 · Android 17 · MediaTek MT6993 · Mali-G1-Ultra MC12, Arm driver r54p1

- **Symptom:** the GPU process of a Chromium program dies with `SIGSEGV` again and again, 20 times in
  4.5 seconds in one case. The program then falls back to software drawing.
- **Cause:** the driver reads the first word of `VkInstance` as a pointer to data that Android's loader
  puts there. A program that opens the driver itself leaves a fixed marker in its place, and the driver
  follows it as an address.
- **Fix:** in the code that loads the driver: replace the marker with a pointer to a block of zeros.

## What to do

This matters if you open the `hwvulkan` module yourself, without `libvulkan.so`, to use a phone's driver
from a Linux program.

- For each `VkInstance` and `VkPhysicalDevice` the driver returns, check whether the first word is
  `HWVULKAN_DISPATCH_MAGIC` (`0x01cdc0de`).
- If so, store the address of a zeroed block that stays valid. The driver reads at offsets 248 and 256,
  so make it larger than that. The zeros stand for "no layers".
- Leave devices, queues and command buffers to the loader you use.

## How to check

The crash is in `libGLES_mali.so`, and a register holds `0x01cdc0de`. The instruction at fault reads from
that value plus 256.

## Details

Android's loader replaces the marker with its own instance data. The driver goes from the device to the
instance and reads two fields there: the list of layers and its length.

## Tested on

- Claude Desktop, an Electron program, in xp. With the change no GPU process died and the GPU was in use.

**Also searched as:** `exit_code=11`
