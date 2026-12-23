---
component: Android NDK r29 and r30 with a Linux distribution's clang
status: workaround-tested
---

# Android NDK on ARM64 Linux: `arm_neon.h` errors and "unable to find library -lgcc"

ARM64 Linux build machine · NDK r29 or r30 · Ubuntu's clang 21.1.8

- **Symptom:** the NDK's own compiler won't run on ARM64 Linux. With the distribution's clang in its place,
  the build stops with "incompatible constant for this `__builtin_neon` function" in `arm_neon.h`, or
  `unable to find library -lgcc`.
- **Cause:** Google ships the Linux NDK for x86-64 only. A replacement clang needs its own version of
  some headers, and looks for a runtime library that Android doesn't use.
- **Fix:** in a copy of the NDK: keep its Android files, use a distribution clang of the same major version
  with its own headers, and pass the three options below.

## What to do

Use a copy of the NDK. Keep the folder name `linux-x86_64`, because tools such as `cargo-ndk` 4.1.2 look for
exactly that. Below, `$T` is the copy's `toolchains/llvm/prebuilt/linux-x86_64`.

1. Install `clang-21`, `lld-21` and `llvm-21`. The NDK's `$T/lib/clang/` folder must have the same major
   number, 21 for r29 and r30.
2. Replace the contents of `$T/lib/clang/21/include` with those of `/usr/lib/llvm-21/lib/clang/21/include`.
   Then add back the headers that only the NDK has, such as `omp.h`. Leave `$T/lib/clang/21/lib` alone.
3. Save these options as `$T/bin/android.cfg`:

   ```
   --sysroot=<CFGDIR>/../sysroot
   --rtlib=compiler-rt
   --unwindlib=libunwind
   ```

4. Replace `$T/bin/clang` and `clang++` with scripts that run `/usr/bin/clang-21` and `clang++-21` with
   `-resource-dir=$T/lib/clang/21`. When an argument matches `--target=*android*`, add
   `--config=$T/bin/android.cfg` as well.
5. Link the other tools in `$T/bin`, such as `ld.lld` and `llvm-ar`, to those in `/usr/lib/llvm-21/bin`.

The NDK's `aarch64-linux-android<API>-clang` scripts then work unchanged.

## How to check

`$T/bin/aarch64-linux-android33-clang --version` should name your distribution's clang. If x86-64 emulation is
installed, leftover x86-64 tools run without a word, so check with `file $T/bin/*` too.

## Details

`arm_neon.h` is generated for one exact compiler. The NDK's clang 21 is a development snapshot, and the codes
in that header changed before 21.1.8. The options go in a file because clang warns about an unused
`--unwindlib` when it only compiles, which breaks builds that use `-Werror`.

Comparing the patches of NDK r29's clang with 21.1.8 found that 35 of 46 were already in it. Of the rest, one
changes the code the compiler produces: Android switches off one optimization of comparisons. No fault from
that difference is known.

## Tested on

- An ARM64 Ubuntu 26.04 virtual machine with clang 21.1.8. Mesa and a whole app were built this way, and the
  app ran on a Lenovo TB710FU.
- The header error was seen with NDK r29. The method was used with r30 later, but r30's compiler patches
  weren't compared.
- As of October 2026 Google offered no ARM64 Linux NDK, and called it
  ["not on the roadmap"](https://github.com/android/ndk/discussions/1890).

## See also

[Gradle downloads an x86-64 aapt2 on ARM64 Linux](android-gradle-aapt2-on-arm64-linux.md)
