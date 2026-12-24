---
devices: [PKM110]
component: Arm's Mali Vulkan driver r44p1 (dynamic cull mode)
status: fixed-upstream
fixed_in: "Arm driver r49p3 and r52p0 (erratum 3786517)"
---

# Lines and points disappear with face culling on Mali-G615

📱 OPPO PKM110 · Android 16 · Dimensity 8350 · Mali-G615 MC6, Arm driver r44p1

- **Symptom:** with face culling on, OpenGL and Vulkan programs lose their lines and points. Triangles
  look right.
- **Cause:** when the cull mode is dynamic state, the driver also culls lines and points. Culling
  should affect only triangles.
- **Fix:** fixed by Arm in r49p3 and r52p0, which arrive with a system update. In a program or layer:
  set the cull mode to none while drawing lines or points.

## What to do

Set the cull mode to `VK_CULL_MODE_NONE` before drawing lines or points, and restore the requested mode
for the next triangles. In OpenGL, disable `GL_CULL_FACE` for those draws.

To choose drivers, xp applies this before r52, the cutoff used by [ANGLE's
workaround](https://chromium.googlesource.com/angle/angle/+/2128904d0567f8630f2a96f2332949f42d45a451/src/libANGLE/renderer/vulkan/vk_renderer.cpp#6673).
ANGLE turns off dynamic cull mode altogether instead. The cutoff doesn't mean that every earlier
release is affected.

## How to check

Turn on dynamic cull mode and dynamic primitive topology, set `VK_CULL_MODE_FRONT_AND_BACK`, draw each
shape on its own and read the image back. Draw all three: a triangle alone would look like a pass.

| Shape | Expected | Android's Vulkan on r44p1 |
|---|---|---|
| Horizontal line | Visible | Missing |
| Single point | Visible | Missing |
| Triangle | Hidden | Hidden |

The [Vulkan reference](https://docs.vulkan.org/refpages/latest/refpages/source/VkCullModeFlagBits.html)
defines the setting in terms of triangles.

## Details

The fault first showed up in OpenGL through Mesa Zink. The test above uses Android's own Vulkan loader,
which rules out Zink as the cause. With culling off for lines and points, the OpenGL checks passed.

[Arm erratum 3786517, page 23](https://documentation-service.arm.com/static/6867b07546dc1e49e34b800d#page=23)
documents the fault and its fixes.

## Tested on

- 📱 PKM110, through Android's Vulkan loader and through Zink.
- **Not affected:** 📱 Honor LDY-AN00 (Mali-G1-Ultra, r54p1) and ▤ Lenovo TB710FU (Adreno 750), without
  the workaround.
- The first fixed releases, r49p3 and r52p0, were not tested.

**Also searched as:** vkCmdSetCullMode
