---
devices: [CPH2343, TB710FU, PKM110]
component: Mesa in Flatpak's runtimes on Android devices
status: workaround-tested
---

# Flatpak apps print "ZINK: failed to choose pdev" and "egl: failed to create dri2 screen" on an Android device

📱 OPPO CPH2343 · Android 13 (ColorOS 13) · Snapdragon 695 · Adreno 619<br>
▤ Lenovo TB710FU · Android 16 (ZUXOS 1.5) · Snapdragon 8 Gen 3 · Adreno 750<br>
📱 OPPO PKM110 · Android 16 (ColorOS 16) · Dimensity 8350 · Mali-G615

- **Symptom:** Flathub apps print `ZINK: failed to choose pdev` and `egl: failed to create dri2 screen`. They open, but
  draw without the GPU, although other Linux programs on the device use it.
- **Cause:** a Flatpak app doesn't use the system's graphics driver. It brings its own Mesa in its runtime, and that one
  finds no Vulkan driver for the device's GPU. With a driver supplied,
  [a hidden `/sys/dev`](#if-the-driver-is-there-but-opengl-still-runs-on-the-cpu) can still keep apps off the GPU.
- **Fix:** in the Linux environment: supply the GPU driver as a Flatpak GL extension. Until then, choose software
  drawing yourself.
  - **Workarounds for users:** set two variables for all Flatpak apps, as below. The messages stop, but the GPU stays
    unused.

## What to do

**Choose software drawing** for apps that were installed for the whole system:

```sh
sudo flatpak override \
  --env=LIBGL_ALWAYS_SOFTWARE=1 \
  --env=VK_DRIVER_FILES=/usr/lib/aarch64-linux-gnu/GL/default/vulkan/icd.d/lvp_icd.aarch64.json
```

For apps installed with `--user`, run `flatpak override --user` with the same settings. They ignored the system-wide
ones here.

If apps then close with `SIGILL`, the processor's name promises more than its kernel allows. See
[SIGILL in llvmpipe](llvmpipe-sigill-without-sve.md).

**To use the GPU,** build a driver as an extension of `org.freedesktop.Platform.GL`. Flatpak finds it by its name in the
variable `FLATPAK_GL_DRIVERS`. Build it against the oldest runtime you support: a Mesa built on Ubuntu 26.04 needed a
newer glibc than the 25.08 runtime has. xp has such an extension, and apps draw on the GPU with it.

### If the driver is there but OpenGL still runs on the CPU

Start the app with `flatpak run -v <app>` and look for `Not sharing /sys/dev with sandbox: Permission denied`.

Flatpak passes `/sys/dev` and `/sys/devices` on only if it may read them. Android doesn't let an app list either. Mesa's
libraries look up the GPU's device node there, don't find it, and EGL falls back to the CPU.

**In the host app** that runs the Linux environment: answer `access()` and `faccessat()` for reading on exactly these two
folders with success, as Linux does. Listing them can go on failing. The entry `/sys/dev/char/<major>:<minor>` of the
render node has to exist below them.

## How to check

```sh
flatpak override --show            # add --user for your own
flatpak run --command=sh <app> -c 'ls /usr/lib/*/GL'
```

The second command lists the drivers the app can see.

## Tested on

- The messages: GNOME Calculator on the CPH2343, 12 October 2026.
- Software drawing: GNOME Text Editor on the TB710FU and the PKM110, 15 October 2026, with no Zink message left.
  Runtimes: GNOME 50 and 51, Freedesktop 25.08.
- The hidden `/sys/dev`: PKM110, 21 November 2026. With the two folders shared, Zink drew on the Mali-G615
  inside the sandbox of apps on Freedesktop 24.08 and 26.08. It also did on a Lenovo TB336FU with 26.08.
  Both were checked by reading the picture back, not in a window.

**Also searched as:** lavapipe
