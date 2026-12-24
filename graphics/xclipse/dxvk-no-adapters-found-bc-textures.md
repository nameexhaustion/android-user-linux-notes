---
devices: [SM-S731B, PKM110]
component: DXVK on Samsung's Xclipse and Arm's Mali drivers
status: observed
---

# "DXVK: No adapters found": Windows games don't start on Xclipse and Mali GPUs

📱 Samsung SM-S731B · Android 17 · Xclipse 940, driver SPAL 25.3.3<br>
📱 OPPO PKM110 · Android 16 · Mali-G615, Arm driver r44p1

- **Symptom:** a Direct3D 11 program under Wine fails to create its graphics device. DXVK's log ends with "No
  adapters found".
- **Cause:** DXVK needs Vulkan features that these drivers don't have. On the Xclipse it is BC texture
  compression. The Mali driver lacks that and more.
- **Fix:** none known in DXVK.
  - **Workarounds for users:** partial, on the Mali phone: use Wine's own Direct3D (WineD3D), which draws with OpenGL.

## What to do

Take DXVK's `d3d11.dll` and `dxgi.dll` out of use, so that Wine loads its own versions. With `winetricks` or a
launcher, turn DXVK off for that program. Expect it to be slower.

This was tried on the PKM110 only, with OpenGL through Mesa Zink.

## How to check

Look in DXVK's log for the feature it names:

```text
Skipping: Device does not support required feature 'dualSrcBlend'
DXVK: No adapters found
```

`vulkaninfo` lists the driver's features. DXVK requires all of these, among others:

| Vulkan feature | Xclipse 940, SPAL 25.3.3 | Mali-G615, r44p1 | Mali-G1-Ultra, r54p1 |
|---|---|---|---|
| `textureCompressionBC` | No | No | No |
| `dualSrcBlend` | Not the reason given | No | Yes |
| `robustBufferAccess2` | Not the reason given | No | Yes |

## Details

DXVK 3.1.1 recognised Samsung's driver and turned it down for the missing BC compression alone. Windows games
ship most textures in BC formats, and mobile GPUs often support only ETC2 and ASTC. The software renderer was
skipped too, so no device was left.

On the PKM110 with WineD3D, Unigine Superposition 1.1 ran its Direct3D 11 test at 540p Low with a score of 808, about
26 frames per second.

On the ▤ Honor YLE-W09 (Adreno 829), Qualcomm's driver and Mesa's Turnip both have BC and the other features DXVK needs.

## Tested on

- SM-S731B with Unigine Superposition 1.1 in Wine 11.21 for ARM64, with FEX and DXVK 3.1.1. WineD3D wasn't tried
  there.
- PKM110 with the same benchmark, November 2026.
- 📱 Honor LDY-AN00 (Arm r54p1): only its list of features was read.
- On 22 December 2026, DXVK's current source still required the three features above.

## References

- DXVK: [dxvk_device_info.cpp](https://github.com/doitsujin/dxvk/blob/master/src/dxvk/dxvk_device_info.cpp), the
  list of required features
- DXVK: [issue 4944](https://github.com/doitsujin/dxvk/issues/4944), closed. A project member says Mali lacks
  hardware features that DXVK needs, and that emulating them is out of scope.

**Also searched as:** Failed to initialize DXVK · BC1 · BC7 · S3TC · DXT · Exynos 2400
