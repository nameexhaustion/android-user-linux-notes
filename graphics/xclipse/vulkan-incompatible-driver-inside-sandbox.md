---
devices: [SM-S731B]
component: Samsung's Vulkan driver SPAL 25.3.3 in a Flatpak or bubblewrap sandbox
status: workaround-tested
---

# VK_ERROR_INCOMPATIBLE_DRIVER in a Flatpak or bubblewrap sandbox on Samsung's Xclipse

📱 Samsung SM-S731B · Android 17 · Exynos 2400 · Xclipse 940, driver SPAL 25.3.3

- **Symptom:** Vulkan works on the phone, but `vkCreateInstance` fails with `VK_ERROR_INCOMPATIBLE_DRIVER` inside the
  sandbox. With `VK_LOADER_DEBUG=all`, the driver itself returns `VK_ERROR_INITIALIZATION_FAILED`.
- **Cause:** while the instance is created, Samsung's driver lists `/dev/dri`, then looks for the GPU's device node and its
  description in `/sys`. In the sandbox, xp refused that. An ordinary sandbox without these entries should fail the same way
  (not tried).
- **Fix:** in the sandbox or host app: give the program the GPU's own render node and the entries below.
  - **Workarounds for users:** choose
    [software drawing for Flatpak apps](../mesa/flatpak-zink-failed-to-choose-pdev.md#what-to-do).

## What to do

The driver needs all of these before it creates an instance:

- a listing of the folder `/dev/dri`;
- the real render node of the Samsung GPU, one that answers the driver's own requests. A placeholder with the right name isn't
  enough;
- three entries for that node in `/sys`: the folder `device/drm`, the link `device/subsystem` and the file
  `device/uevent`.

It doesn't need the display's node or the primary node. Leave those out.

A program with the render node can send work to the kernel's GPU driver. Give it only to sandboxes that are meant to
use the GPU. In Flatpak that is the permission `--device=dri`.

## How to check

```sh
VK_LOADER_DEBUG=all vulkaninfo --summary     # inside the sandbox and outside it
```

If the driver loads in both places but fails only inside, compare `/dev/dri` and the three `/sys` entries.

## Details

To find the list, the driver ran outside a sandbox with entries taken away. Without any one of the three `/sys` entries,
no instance was created. With the display's node and the primary node hidden,
drawing and compute tests passed. That doesn't show that every other file the driver opens is optional.

## Tested on

- xp, 26 November 2026. After the change, GNOME Calculator, Firefox and `vkcube` from Flatpak used the Xclipse. With
  the `dri` permission removed, Vulkan failed again and Calculator still drew in software.
- The driver was always loaded through xp's own Vulkan layer, and it was xp that refused the driver the folder `/dev/dri` in
  the sandbox. Another way of loading the driver, or an ordinary sandbox without xp, wasn't tried.
- Other Xclipse models and driver versions weren't tried.

**Also searched as:** bwrap · SGPU
