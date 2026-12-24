---
component: Termux terminal-emulator 0.118.0 (libtermux.so)
status: observed
---

# `libtermux.so` isn't aligned for 16 KB pages

Android 15 and later on devices with 16 KB pages · terminal-emulator 0.118.0

- **Symptom:** the build or Google Play warns that `libtermux.so` doesn't support 16 KB pages. On such a device,
  Android 15 can't load it, and Android 16 may run the app in a compatibility mode with a warning.
- **Cause:** the `terminal-emulator` library 0.118.0 contains a `libtermux.so` linked for 4 KB pages.
- **Fix:** in the app's build: compile `libtermux.so` from source with 16 KB alignment and put it into the app's
  own `jniLibs`. It loads on a device with 4 KB pages. We had no device with 16 KB pages to test on.

## What to do

1. Build the library's C source with the NDK, adding `-Wl,-z,max-page-size=16384`. NDK 28 and later do this by
   default.
2. Put the result in `app/src/main/jniLibs/arm64-v8a/libtermux.so`. The app's own file wins over the one from
   the library.
3. Check whether a newer release already has the fix. We looked only at 0.118.0.

## How to check

```sh
llvm-readelf -lW libtermux.so | grep LOAD
```

The last column must be `0x4000` or more for every line. Do this for every `.so` in the APK.

## Tested on

- 7 October 2026: the library's file was checked, and a replacement ran on an OPPO CPH2343 with 4 KB pages.

## References

- [Support 16 KB page sizes](https://developer.android.com/guide/practices/page-sizes)
- [termux-app](https://github.com/termux/termux-app)

**Also searched as:** 16 KB page size · `PT_LOAD`
