---
devices: [CPH2343]
component: Linux process_vm_readv() and the memory map lock
status: timing-tested
---

# `process_vm_readv` takes 1 to 10 ms at times in programs with many threads

📱 OPPO CPH2343 · Android 13 (ColorOS 13) · Snapdragon 695 · kernel 5.4

- **Symptom:** a tool that reads a program's memory with `process_vm_readv()` is usually fast, but some calls take
  milliseconds. This happens while other threads of the program start, map or free memory.
- **Cause:** the call takes the target's memory map lock (`mmap_lock`) to find the pages. It waits whenever another
  thread holds that lock to change the map.
- **Fix:** in the tool: if it runs inside the same process, read the memory directly and recover from faults.

## What to do

This matters for system call emulators and sandboxes that run in the program's own process, such as a `SIGSYS` handler
that reads a path argument.

- **Same process:** copy with ordinary loads. Install a `SIGSEGV` and `SIGBUS` handler that recognises faults from the
  copy routine by their program counter and continues at an exit that returns `EFAULT`. Pass all other faults to the
  program.
- **Stay async-signal-safe,** and make sure these two signals aren't blocked while you copy. A fault with its signal
  blocked kills the process.
- **Another process,** as with `ptrace`: there is no direct way around the lock. Read more with each call, so that you
  make fewer.

## Details

The measurements are from an emulator that handles file system calls inside the program, with about one read per
handled call:

| Load | Share of the handler's time spent in `process_vm_readv` |
|---|---|
| Parallel builds on an ARM64 virtual machine | 30% |
| An incremental build on the phone | 33% |

An experimental build that read directly, without any protection against bad pointers, spent about 20% less time in
the handler during the phone's incremental build, and 8% less when nothing had to be built.

## Tested on

- xp on the CPH2343 and an ARM64 Ubuntu virtual machine, 1 October 2026.
- The numbers for direct reading come from the unprotected experiment. The version with fault recovery has no timing
  in that record.
- That the stalls come from the lock follows from the kernel's code and from when they happened.

**Also searched as:** `mmap_sem` · proot · latency
