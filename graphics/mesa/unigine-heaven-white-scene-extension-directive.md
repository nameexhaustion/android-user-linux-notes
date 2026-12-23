---
devices: [PKM110]
component: Unigine Heaven's GLSL shaders and Mesa's per-program settings
status: workaround-tested
---

# Unigine Heaven is white in Wine: "#extension directive is not allowed in the middle of a shader"

📱 OPPO PKM110 · Android 16 (ColorOS 16) · Mali-G615

- **Symptom:** Heaven 4.0 for Windows runs with its OpenGL renderer, but the scene is white. 85 shaders fail with
  `#extension directive is not allowed in the middle of a shader`.
- **Cause:** Heaven's shaders break a rule of GLSL that Mesa enforces. Mesa has an exception for Heaven, but it didn't
  apply here.
- **Fix:** in Mesa: let the exception match `Heaven.exe` too (not tried, see Details).
  - **Workarounds for users:** start it with `allow_glsl_extension_directive_midshader=true`.

## What to do

```sh
allow_glsl_extension_directive_midshader=true wine Heaven.exe
```

Mesa reads the variable in any driver. It helps other programs with the same message, too.

## How to check

Heaven's log lists the shaders that failed, such as `fragment_hdr_…`.

## Details

Mesa's list of exceptions names the Windows program `heaven.exe`, in small letters, and compares names exactly. The file
started here was `Heaven.exe`. That is the likely reason. Whether the Mesa used here had the entry wasn't checked.

## Tested on

- Heaven 4.0 (32-bit) with Wine 11.21 for ARM64, FEX-2610 and Zink on Arm's driver, in xp, 6 November 2026. With the
  variable, the picture was right and the benchmark finished with 212 points at 960×540, low quality.

## References

- Mesa: [`00-mesa-defaults.conf`](https://gitlab.freedesktop.org/mesa/mesa/-/blob/main/src/util/00-mesa-defaults.conf)
  and [`xmlconfig.c`](https://gitlab.freedesktop.org/mesa/mesa/-/blob/main/src/util/xmlconfig.c), read on 23 December
  2026
