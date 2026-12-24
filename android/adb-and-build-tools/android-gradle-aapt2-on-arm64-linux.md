---
component: Android Gradle Plugin before 9.5, aapt2 for Linux
status: workaround-tested
fixed_in: Android Gradle Plugin 9.5
---

# Gradle downloads an x86-64 `aapt2` that can't run on ARM64 Linux

ARM64 Linux build machine · Android Gradle Plugin 9.4.1 and earlier

- **Symptom:** an Android app build on ARM64 Linux fails when it reaches `aapt2`, the tool that packs an app's
  resources.
- **Cause:** up to version 9.4.1, the Android Gradle Plugin had only an x86-64 `aapt2` for Linux.
- **Fix:** fixed in Android Gradle Plugin 9.5, which picks an ARM64 `aapt2` by itself. On an older one, point
  it at Google's ARM64 build.

## What to do

To stay on an older plugin, download the ARM64 jar from Google's Maven repository and unpack it:

```sh
V=9.5.3-16666295
curl -O https://dl.google.com/android/maven2/com/android/tools/build/aapt2/$V/aapt2-$V-linux_arm64.jar
unzip aapt2-$V-linux_arm64.jar -d ~/aapt2
```

Then build with `-Pandroid.aapt2FromMavenOverride=$HOME/aapt2/aapt2`, or put
`android.aapt2FromMavenOverride` in `gradle.properties` with the full path. Leave the `lib64` folder beside the
program, since it holds the libraries it needs.

`sdkmanager` doesn't check the processor either, and installs x86-64 packages. For `adb`, use the
distribution's package.

## How to check

`file ~/aapt2/aapt2` should say `ARM aarch64`.

## Tested on

- An ARM64 Ubuntu 26.04 virtual machine. Builds with plugin 9.5.3 also used the override, with the same
  `aapt2` the plugin would pick. That the plugin picks it unaided comes from its source.
- The first ARM64 jar was published for 9.5.0-alpha08 (checked 2026-10-13). There is none for 9.4.1.
- The packed resources weren't compared with those of an x86-64 build.

## See also

[NDK errors with a distribution's clang on ARM64 Linux](android-ndk-clang-errors-on-arm64-linux.md)

**Also searched as:** AGP
