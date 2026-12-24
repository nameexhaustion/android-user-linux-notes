---
devices: [YLE-W09, LDY-AN00, PKM110, SM-X610, TB336FU, CPH2343]
component: Android's linker namespaces, the vendor's libOpenCL.so
status: workaround-tested
---

# OpenCL on Android: libOpenCL.so is "not accessible for the namespace" from a native program

▤ Honor YLE-W09 · Android 16 · Adreno 829<br>
📱 Honor LDY-AN00 · Mali-G1-Ultra<br>
📱 OPPO PKM110 · Android 16 · Mali-G615<br>
▤ Samsung SM-X610 · Android 16 · Mali-G68<br>
▤ Lenovo TB336FU · Android 15 · Mali-G57<br>
📱 OPPO CPH2343 · Android 13 · Adreno 619

- **Symptom:** the device has an OpenCL driver, but a native program finds no platform. `dlopen("libOpenCL.so")` says
  "not found", and the full path says "not accessible for the namespace".
- **Cause:** Android keeps the vendor's libraries in a linker namespace of their own. A separate executable that an app
  starts doesn't get the vendor libraries that the app itself may use.
- **Fix:** in the native program: load the library with `android_load_sphal_library()` from `libvndksupport.so`. In an
  ordinary app: declare the library in the manifest.

## What to do

**In a separate executable** built for Android, load it the way Android's own Vulkan loader loads the vendor's Vulkan
driver:

```c
void *vs = dlopen("libvndksupport.so", RTLD_NOW);
void *(*load)(const char *, int) =
    vs ? (void *(*)(const char *, int))dlsym(vs, "android_load_sphal_library") : NULL;
void *cl = load ? load("libOpenCL.so", RTLD_NOW) : NULL;
```

Then look up `clGetPlatformIDs` and the rest with `dlsym(cl, …)`. The function isn't part of the public NDK, so check
for `NULL`.

**In an ordinary app's own process,** use Android's documented way. An app that targets Android 12 or later adds this
inside `<application>`, and then loads the library by name (not tested here):

```xml
<uses-native-library android:name="libOpenCL.so" android:required="false" />
```

It works only if the maker lists the library in `/vendor/etc/public.libraries.txt`.

**From a glibc program,** such as one in an Ubuntu chroot or container, neither works: the library is built for
Android's own C library. You need a bridge to Android's side, as xp has, or
[Mesa's rusticl](../../graphics/mesa/rusticl-opencl-no-device-zink.md).

## How to check

`adb shell cat /vendor/etc/public.libraries.txt` shows what the maker offers to apps. The YLE-W09 lists `libOpenCL.so`,
and the plain `dlopen` in a separate executable failed all the same.

On the SM-X610 `libOpenCL.so` is a link to `libGLES_mali.so`, so a search for a separate driver file may mislead you.

## Tested on

- xp, on 3 and 4 November 2026, in a process running as the app's own user. On all six devices the library loaded this
  way, and a test program and Geekbench 7's 11 OpenCL workloads ran. The YLE-W09 ran only the test program.
- The two error messages are from the YLE-W09. Termux itself wasn't tried.
- To offer the library to Linux programs through `ocl-icd`, see
  [Qualcomm's library is skipped as an ICD](../../graphics/adreno/opencl-icd-qualcomm-library-skipped.md).

## References

- Android: [`<uses-native-library>`](https://developer.android.com/guide/topics/manifest/uses-native-library-element)
  and [namespaces for native libraries](https://source.android.com/docs/core/permissions/namespaces_libraries)
- AOSP:
  [Vulkan's loader](https://android.googlesource.com/platform/frameworks/native/+/main/vulkan/libvulkan/driver.cpp),
  which calls the same function

**Also searched as:** OpenCL Android
