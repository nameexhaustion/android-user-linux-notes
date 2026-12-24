---
devices: [YLE-W09, CPH2343]
component: "Qualcomm's libOpenCL.so, ocl-icd"
status: workaround-tested
---

# ocl-icd skips Qualcomm's libOpenCL.so, so clinfo shows no Adreno platform

▤ Honor YLE-W09 · Android 16 · Snapdragon 8 Gen 5 · Adreno 829, OpenCL 3.0<br>
📱 OPPO CPH2343 · Android 13 · Snapdragon 695 · Adreno 619, OpenCL 2.0

- **Symptom:** Qualcomm's library can't serve as a driver (ICD) for `ocl-icd`, the OpenCL loader of Linux distributions.
  `ocl-icd` skips it, so `clinfo` doesn't list the GPU.
- **Cause:** Qualcomm's `libOpenCL.so` is itself such a loader, placed in front of the real driver. It doesn't announce
  `cl_khr_icd`, which `ocl-icd` insists on. Both also want to own the first word of every OpenCL object.
- **Fix:** in the package that offers the driver: put a small ICD of your own between the two, which wraps every object.

## What to do

A loader finds the functions of an OpenCL object through the pointer in its first word. Qualcomm's library does this
with its own objects, and `ocl-icd` would do it with the same ones. Overwriting the word would break Qualcomm's side.

So the ICD in between has to:

1. Give the program its own objects: `{your function table, Qualcomm's handle}`.
2. Unwrap every handle that goes in. That includes handles inside lists, context and memory properties, image
   descriptions, and the values passed to `clSetKernelArg`.
3. Wrap every handle that comes back, also from `clGet*Info` and callbacks, with one wrapper for each handle.
4. Export `clGetPlatformInfo`, and add `cl_khr_icd` to the platform's extensions.

**`OCL_ICD_ASSUME_ICD_EXTENSION=1` isn't enough.** It only turns the check for the extension off. The conflict over the
first word stays.

**A program that needs only this driver** can skip `ocl-icd` and call Qualcomm's library directly.

The library is also hard to load in the first place: see
[OpenCL on Android](../../android/app-sandbox/opencl-library-not-accessible-for-namespace.md).

## How to check

`llvm-nm -D libOpenCL.so | grep khrIcd` lists loader functions if the library is a loader. On the YLE-W09 the driver
itself is `libOpenCL_adreno.so`.

## Details

**When to free a wrapper.** xp frees one when the driver's reference count is about to reach zero. With Arm's driver, an
event that the program has released is still held by the driver: 1,010 of 1,015 wrappers were still in use at the end of
a test. The number stayed bounded, because the driver reuses the addresses. Expect that when you test for leaks.

## Tested on

- xp's ICD with `ocl-icd` 2.3.4, on 3 and 4 November 2026. A test program passed on both devices, with callbacks and
  100,000 queued commands. On the CPH2343 Geekbench 7 completed all 11 OpenCL workloads.
- That `ocl-icd` skips the platform follows from its source and the missing extension. The conflict over the first word
  was found by reading how both libraries work, not by letting it crash.

## References

- Khronos: [`cl_khr_icd`](https://registry.khronos.org/OpenCL/specs/3.0-unified/html/OpenCL_Ext.html#cl_khr_icd)
- [`ocl-icd`'s loader](https://github.com/OCL-dev/ocl-icd/blob/master/ocl_icd_loader.c), with the check and the variable

**Also searched as:** OpenCL Android · `/etc/OpenCL/vendors` · ICD loader
