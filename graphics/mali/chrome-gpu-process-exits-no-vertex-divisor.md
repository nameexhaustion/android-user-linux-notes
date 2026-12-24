---
devices: [PKM110]
component: Arm's Vulkan driver r44p1 under Mesa Zink, VK_EXT_vertex_attribute_divisor
status: workaround-tested
---

# Chrome's GPU process exits with "Requested version is not supported" on Mali with Zink

📱 OPPO PKM110 · Android 16 · Mali-G615 MC6, Arm driver r44p1

- **Symptom:** OpenGL programs run on Zink, but only with OpenGL ES 2.0. Chrome's GPU process asks for ES 3.0 and exits
  with "Requested version is not supported".
- **Cause:** the driver doesn't offer the Vulkan extension `VK_EXT_vertex_attribute_divisor`. Without it, Zink can't
  offer instanced arrays, which OpenGL ES 3.0 includes.
- **Fix:** in the driver: offer the extension. A driver layer can do it for a divisor of 1, as below.

## What to do

**In a driver layer** between Zink and the driver:

1. List `VK_EXT_vertex_attribute_divisor`, but only when the driver has neither this name nor
   `VK_KHR_vertex_attribute_divisor`.
2. Report `vertexAttributeInstanceRateDivisor` as supported, with a `maxVertexAttribDivisor` of 1. That is what plain
   Vulkan does for per-instance data anyway.
3. Take the extension's structures out of the calls before they reach the driver.

**The limit:** Zink reduces larger divisors to 1. A program that repeats data for every two or more instances
(`glVertexAttribDivisor` above 1) then draws wrongly.

## How to check

```sh
vulkaninfo | grep vertex_attribute_divisor     # nothing for the GPU means the extension is missing
eglinfo -B                                     # with this fault, the OpenGL ES profile stops at 2.0
```

If Zink doesn't start at all on this driver, [`nullDescriptor`](zink-software-rendering-no-null-descriptor.md) is
missing first.

## Tested on

- Mesa Zink in xp, 1 October 2026. With the layer, Zink reported OpenGL ES 3.1, and Chrome and Firefox ran WebGL on the
  GPU. The same build of the layer also worked around two other gaps in this driver:
  [missing file descriptors](vkgetmemoryfdkhr-success-without-fd.md) and
  [plane offsets](video-frames-fail-nonzero-plane-offset.md).
- A divisor above 1 wasn't tested.
- Arm's r54p1, on a Honor LDY-AN00, lists the extension under its `KHR` name. Zink's source accepts that name too.

## References

- Vulkan:
  [`VK_EXT_vertex_attribute_divisor`](https://registry.khronos.org/vulkan/specs/latest/man/html/VK_EXT_vertex_attribute_divisor.html)
- Mesa: [`zink_screen.c`](https://gitlab.freedesktop.org/mesa/mesa/-/blob/mesa-26.0.8/src/gallium/drivers/zink/zink_screen.c)
  in 26.0.8, where `vertex_element_instance_divisor` depends on the extension

**Also searched as:** `GL_ARB_instanced_arrays` · ANGLE
