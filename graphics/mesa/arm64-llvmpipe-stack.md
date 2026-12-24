---
devices: [TB522FU, YLE-W09, CPH2343]
component: LLVM 22.1.0–22.1.4 on ARM64, used by Mesa llvmpipe
status: fixed-upstream
fixed_in: "LLVM 22.1.5"
---

# Programs crash in eglCreateContext on ARM64 with LLVM 22.1.2

▤ Lenovo TB522FU · Android 16<br>
▤ Honor YLE-W09 (MagicPad 4)<br>
📱 OPPO CPH2343 · Android 13

- **Symptom:** a program that uses Mesa's software renderer dies with a segmentation fault while it
  creates an OpenGL context on a thread with a small stack. Firefox's video process crashes over and
  over.
- **Cause:** one function in LLVM 22's ARM64 code generator needs about 503 KB of stack. A 512 KiB thread
  has almost nothing left for its callers.
- **Fix:** fixed upstream in LLVM 22.1.5. If you control the thread, give it an 8 MiB stack.

## What to do

1. Use a Mesa that loads LLVM 22.1.5 or later, or a distribution build with
   [the backport](https://github.com/llvm/llvm-project/pull/193109).
2. Check which LLVM library the process really loads, since several can be installed:
   `grep libLLVM /proc/<pid>/maps`.
3. In your own program, create the context on a thread with an 8 MiB stack.

## How to check

Create an OpenGL context on llvmpipe from two threads, one with a 512 KiB stack and one with 8 MiB. With
this fault only the small one crashes. No video, browser or Android device is needed.

If Firefox's video process ends with `SIGILL` instead, see
[llvmpipe without SVE](llvmpipe-sigill-without-sve.md).

## Details

| LLVM build in Ubuntu | Stack used by `AArch64AsmPrinter::emitEndOfAsmFile` |
|---|---:|
| 21.1.8 | 1,056 bytes |
| 22.1.2 | 503,136 bytes |

[A change to the ARM64 backend](https://github.com/llvm/llvm-project/commit/9c66a383817cf059e9a1df7c3f91c7371b2ca994)
made a large object a local variable, and
[a later one](https://github.com/llvm/llvm-project/pull/176488) moved it to the heap. The report behind
that fix came from a crash on an LLDB background thread. The llvmpipe test found the same problem
independently. The fix is in 22.1.5, in
[two](https://github.com/llvm/llvm-project/blob/llvmorg-22.1.5/llvm/lib/Target/AArch64/AArch64AsmPrinter.cpp#L781)
[places](https://github.com/llvm/llvm-project/blob/llvmorg-22.1.5/llvm/lib/Target/AArch64/AArch64AsmPrinter.cpp#L2520).

On an ARM64 Ubuntu virtual machine with Mesa 26.2.4 and LLVM 22.1.2, OpenGL and OpenGL ES both failed
three times out of three with 512 KiB, and passed three out of three with 8 MiB.

xp now builds its software renderer with LLVM 22.1.8. It passed the drawing test on 512 KiB threads with
cold and warm shader caches.

## Tested on

- ▤ TB522FU and ▤ YLE-W09: Firefox crashed after hardware video decoding. Every crash report
  examined, 22 and 6 of them, stopped at the same LLVM instruction.
- 📱 CPH2343: the test alone passed with 8 MiB and crashed with 512 KiB.
- The rendering test passed with LLVM 22.1.8. Firefox playback was not repeated with it.

**Also searched as:** SIGSEGV · stack overflow · libLLVM.so.22.1
