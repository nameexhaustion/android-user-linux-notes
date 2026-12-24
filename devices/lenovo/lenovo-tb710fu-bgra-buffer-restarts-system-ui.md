---
devices: [TB710FU]
component: SurfaceFlinger with Adreno 750 gralloc
status: observed
---

# The screen goes away and the system interface restarts when an app shows a BGRA buffer

▤ Lenovo TB710FU · Android 16 (ZUXOS 1.5) · Snapdragon 8 Gen 3 · Adreno 750, driver 512.762.37

- **Symptom:** an app shows a graphics buffer in the `B8G8R8A8` format, and Android's display service,
  SurfaceFlinger, crashes. The system interface restarts with it.
- **Cause:** the tablet lets an app allocate this format, but SurfaceFlinger can't use it when it combines
  windows on the GPU, and aborts.
- **Fix:** in the app: show `R8G8B8A8` buffers only.

## What to do

For developers of compositors, emulators and remote desktops, which often receive BGRA pictures:

- **Swap red and blue** in a shader or a copy, and write into an `R8G8B8A8` buffer.
- **Don't trust the allocation.** On this tablet it succeeds, so it doesn't show whether the format can be displayed.
  `B8G8R8A8` isn't one of the formats in Android's public `AHardwareBuffer` list.

## How to check

The crash report of `surfaceflinger` in `adb logcat -b crash` contains `GaneshBackendTexture::makeImage`.

## Tested on

- The TB710FU on 29 September 2026. Other devices weren't tried with this format.

**Also searched as:** `BGRA_8888` · SurfaceFlinger abort
