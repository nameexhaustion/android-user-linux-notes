---
devices: [SM-S731B, CPH2343]
component: Packaging of a patched Mesa beside a distribution's own, through glvnd
status: workaround-tested
---

# Chrome loses the GPU after a Mesa update when a patched Mesa replaced only some of its files

📱 Samsung SM-S731B · Android 17 (One UI 9) · Exynos 2400 · Xclipse 940<br>
📱 OPPO CPH2343 · Android 13 (ColorOS 13) · Snapdragon 695 · Adreno 619

- **Symptom:** a package replaces `libgallium` or `libEGL_mesa` with a patched build. After the distribution updates
  its own Mesa, Chrome logs `ANGLE Display::initialize error 12289: Failed to get system egl display` and draws on the
  CPU.
- **Cause:** Mesa's libraries only work together with others of exactly the same version. Here Mesa 26.2.4's `libgbm`
  met a patched EGL library from 26.0.8.
- **Fix:** in the package: ship the patched OpenGL libraries as a complete set under names of their own, and select it
  through glvnd.

## What to do

In the steps, `mine` stands for any short name.

1. **Rename the libraries** when you build Mesa, and leave its version out of the names: `libgallium-mine.so`,
   `libEGL_mine.so.0`, `libGLX_mine.so.0`. Each must need only its own set.
2. **Place them.** The first two go into a folder of their own and find each other through a `RUNPATH`.
   `libGLX_mine.so.0` must be on the normal library path, because glvnd loads GLX vendors by name only.
3. **Register EGL** in `/usr/share/glvnd/egl_vendor.d/10_mine.json`. It must sort before Mesa's `50_mesa.json`:

   ```json
   { "file_format_version": "1.0.0",
     "ICD": { "library_path": "/usr/lib/aarch64-linux-gnu/mine/libEGL_mine.so.0" } }
   ```

4. **Move Mesa's `50_mesa.json` away** with `dpkg-divert --rename`, and undo that when the package is removed. If it
   stays, glvnd loads both vendors. Each EGL program then maps two copies of Mesa and LLVM, and lists the GPU twice.
5. **Don't pin Mesa's version.** A pin inside your own package comes too late when both are installed in one go. That
   is what happened here.
6. **Test the way back:** a downgrade, a removal and an installation that breaks off must all leave one working EGL
   vendor.

**For a kernel driver Mesa doesn't know,** choose the OpenGL driver in a file in `/usr/share/drirc.d/`:

```xml
<driconf>
  <device driver="loader" kernel_driver="mydrm">
    <application name="Default">
      <option name="dri_driver" value="zink"/>
    </application>
  </device>
</driconf>
```

The distribution's Mesa can then update freely. You have to rebuild your own for fixes in Mesa and LLVM.

## How to check

Start an OpenGL program and look at what it loaded:

```sh
grep -oE '/[^ ]*(gallium|libEGL|libGLX|libLLVM)[^ ]*' /proc/<pid>/maps | sort -u
```

One `libgallium` should appear, and no file of another Mesa version. To compare with the distribution's Mesa, set
`__EGL_VENDOR_LIBRARY_FILENAMES` to the path of the `50_mesa.json` you moved.

## Tested on

- The fault: Ubuntu 26.04 in xp on the SM-S731B, 10 December 2026. A second system on the same phone, still wholly on
  26.0.8, kept the GPU.
- The separate set: Mesa 26.0.8 beside Ubuntu's 26.2.4 on the CPH2343, the same day. Chrome, Firefox, Xwayland, GTK 4
  and a software rendering run loaded only the separate libraries. Upgrade and downgrade were tested in a separate
  root filesystem.
- It wasn't recorded whether the system on the SM-S731B was then repaired.
