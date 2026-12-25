---
devices: [SM-S731B, TB336FU, CPH2343, PKM110]
component: Mesa Zink 26.2, VK_KHR_maintenance5
status: workaround-tested
---

# Zink doesn't start after updating to Mesa 26.2 on Xclipse, older Mali and older Adreno drivers

📱 Samsung SM-S731B · Android 17 · Exynos 2400 · Xclipse 940<br>
▤ Lenovo TB336FU · Android 15 · Mali-G57, Arm driver r38p1<br>
📱 OPPO CPH2343 · Android 13 · Adreno 619, Qualcomm driver 512.530<br>
📱 OPPO PKM110 · Android 16 · Mali-G615, Arm driver r44p1

- **Symptom:** with Mesa 26.2, OpenGL programs can't use Zink on the phone's own Vulkan driver, although
  on most of these devices they could with Mesa 26.0.
- **Cause:** Mesa 26.2 made the Vulkan extension `VK_KHR_maintenance5` a requirement of Zink. These drivers
  don't offer it.
- **Fix:** in the driver: offer `VK_KHR_maintenance5`. Mesa requires it on purpose, so this isn't a Mesa bug to report.
  If you ship Zink for older drivers, stay before 26.2 or carry a patch of your own.
  - **Workarounds for users:** stay on a Mesa version before 26.2, or use Turnip on an Adreno GPU it supports. On the
    CPH2343 only Turnip helps: its driver also [lacks timeline semaphores](zink-software-rendering-no-timeline-semaphore-adreno-619.md), so no
    Mesa version runs Zink on it.

## What to do

**If you carry a patch,** making the requirement optional isn't enough, because newer Zink code relies on what
the extension guarantees. xp's patch for 26.2.4 had to bring back:

- an explicit default point size;
- the emulated alpha format;
- the restriction on shader objects;
- separate buffers for formats that allow only uniform or only storage use, since a buffer view otherwise
  inherits the use of its buffer.

Mesa removed these paths to simplify Zink. Don't propose the patch there, and expect to adapt it for each new version.

## How to check

Run `vulkaninfo` and look for `VK_KHR_maintenance5` under the device, not under the instance. A device with
Vulkan 1.4 has it built in. A newer Vulkan loader doesn't add it.

## Details

| Driver | `maintenance5` | Mesa 26.2.4 with the patch |
|---|---|---|
| Xclipse 940 | no | Zink runs |
| Mali-G57, r38p1 | no | Zink runs |
| Mali-G615, r44p1 | no | not run |
| Adreno 619, 512.530 | no | not run |
| Mali-G1-Ultra, r54p1 | yes | not run |
| Adreno 829, 512.842 | yes | not run on this driver |

[Mesa's 26.2 release notes](https://docs.mesa3d.org/relnotes/26.2.0.html) cover the release.

## Tested on

- xp, on the device's Vulkan driver. Drawing, tile and depth tests passed on the two devices with Zink
  running.
- The requirement was read in Mesa's source. The failed start without the patch wasn't recorded.
- On Xclipse, Mesa 26.2 also made [Chrome's video white](../xclipse/chrome-white-video-mesa-26-2.md).

## References

- Mesa: [commit cac48876](https://gitlab.freedesktop.org/mesa/mesa/-/commit/cac48876e077), 8 May 2026, marks the extension as required
  ([merge request 41444](https://gitlab.freedesktop.org/mesa/mesa/-/merge_requests/41444))
- Mesa: [merge request 41729](https://gitlab.freedesktop.org/mesa/mesa/-/merge_requests/41729), May 2026, adds it to Zink's documented
  requirements

**Patches from xp:** [zink-support-drivers-without-maintenance5](<../../patches/mesa/zink-support-drivers-without-maintenance5.patch>)

**Also searched as:** Zink fails to start · software rendering
