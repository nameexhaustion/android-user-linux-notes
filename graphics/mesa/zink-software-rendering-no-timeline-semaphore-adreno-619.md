---
devices: [CPH2343]
component: Mesa Zink on Qualcomm's Vulkan 1.1 driver
status: workaround-tested
---

# OpenGL silently runs on the CPU (llvmpipe) on an Adreno 619: Zink needs timeline semaphores

📱 OPPO CPH2343 · Android 13 (ColorOS 13) · Snapdragon 695 · Adreno 619, Qualcomm's driver (Vulkan 1.1.128)

- **Symptom:** OpenGL and OpenGL ES programs for Linux work but are slow, because Mesa draws with llvmpipe on the CPU.
  Nothing crashes. `eglinfo -B -p surfaceless` says "failed to create dri2 screen".
- **Cause:** Zink, Mesa's OpenGL on top of Vulkan, requires timeline semaphores. This driver offers only Vulkan 1.1 and
  doesn't have them, so Zink gives up and Mesa takes the next driver.
- **Fix:** in the app or container that chooses the driver: use Qualcomm's driver only if it has timeline semaphores,
  and Turnip otherwise.
  - **Workarounds for users:** use the Turnip driver instead.

## What to do

**If you choose the driver for others,** look for `VK_KHR_timeline_semaphore`, or for `timelineSemaphore` in the Vulkan
1.2 features. xp takes a shortcut that an app can use before any Linux program runs: it picks Qualcomm's driver only
where Android reports Vulkan 1.2 or newer in `PackageManager.FEATURE_VULKAN_HARDWARE_VERSION`.

Zink has [other requirements](https://docs.mesa3d.org/drivers/zink.html) too. Since Mesa 26.2 an older driver can also
fail for lack of [`VK_KHR_maintenance5`](zink-26-2-needs-maintenance5.md).

## How to check

```sh
eglinfo -B -p surfaceless          # llvmpipe as the renderer means the CPU
vulkaninfo | grep -i timeline      # nothing for the device means that Zink can't use it
```

If Zink is asked for by name, with `MESA_LOADER_DRIVER_OVERRIDE=zink`, current Mesa should print
"zink: KHR_timeline_semaphore is required". That was read in the source, not seen here.

## Tested on

- CPH2343, on 4 October and 21 November 2026. With Turnip, the same phone reports Vulkan 1.3 and runs Zink.
- OpenCL through [Mesa's rusticl](rusticl-opencl-no-device-zink.md) uses Zink as well and found no GPU with Qualcomm's
  driver.
- Other old Adreno models weren't tried.

## References

- Mesa: [`zink_screen.c`](https://gitlab.freedesktop.org/mesa/mesa/-/blob/main/src/gallium/drivers/zink/zink_screen.c),
  the check, read on 23 December 2026

**Also searched as:** software rendering
