---
devices: [YLE-W09, PKM110]
component: sandboxes and emulators that handle system calls in a SIGSYS handler
status: workaround-tested
---

# Go programs crash on ARM64 in a sandbox that handles system calls with SIGSYS

▤ Honor YLE-W09 · Snapdragon 8 Gen 5<br>
📱 OPPO PKM110 · Android 16 (ColorOS 16) · Dimensity 8350

- **Symptom:** Go programs such as `snapd`, `go build` or `docker build` crash or hang at random inside the
  sandbox. Some die with a plain segmentation fault (exit 139) and no Go traceback.
- **Cause:** the sandbox's signal handler breaks one of two things Go relies on: a small signal stack, or
  the ARM64 register `x28`.
- **Fix:** in the sandbox: run the handler on a stack of its own, and restore the program's `x28` before any
  wait in which the program's own signals can arrive.

This page is for people who write such sandboxes: programs that trap system calls with seccomp and carry
them out in a `SIGSYS` handler. Ordinary Linux and ordinary containers don't do this.

## What to do

| What you see | Cause | Fix |
|---|---|---|
| Corrupt Go heap, a crash or hang that moves around | The handler overran Go's 32 KiB signal stack into the heap | If the program's signal stack is under 64 KiB, switch to your own |
| Exit 139 without a Go traceback, often when a child process ends | A Go signal handler ran while `x28` held the sandbox's value | Load the program's `x28` before the blocking call, and put yours back after |
| "Bad system call", at random | `SIGSYS` was blocked when the next call was trapped, so the kernel killed the process | Keep `SIGSYS` unblocked for real, and only pretend to the program that it is blocked |

## How to check

- **Stack:** fill a 32 KiB signal stack with a pattern, make a few path calls such as a relative `openat`,
  and see how much of the pattern is gone.
- **Register:** have a `SIGCHLD` handler record the interrupted `x28` during a `waitid`.

## Details

**Stack.** The kernel's signal frame alone took 5.5 KiB. The sandbox's deepest handlers used 19 to 23 KiB
more, and a second fault on top could use up the rest. One of five `snap install firefox` runs crashed.
With a separate stack, 12 of 12 finished. Switching cost about 145 ns for each trapped call on an ARM64
virtual machine.

**Other small stacks.** Threads in Rust programs have signal stacks of only 8 KiB on x86-64 and 16 KiB on ARM64. A child made with
`vfork` or `posix_spawn` runs on its parent's memory, and musl gives it 5 KiB: `gdb` crashed on
the PKM110 without a handler stack of its own. A handler that carries out `execve` needed
12 to 14 KiB there, at worst about 30. Give such a child a signal stack of its own with a guard page. When handlers were nested,
64 KiB ran out in about one of ten runs. xp uses 128 KiB.

**Register.** Go on ARM64 without cgo keeps a pointer to the current goroutine in `x28`. On x86-64 it is in
thread-local storage, so the fault doesn't show there. `os/exec` waits with `waitid`, and the child's
`SIGCHLD` arrives during exactly that wait. Go blocks all signals in its handler, which is why the crash
prints nothing. The register check failed five times out of five, and `go build` crashed. Both passed after
the fix.

## Tested on

- xp, which handles many system calls this way. The stack fault was seen on the YLE-W09 and the register fault
  on the PKM110.
- "Bad system call" came from x86 programs under the FEX emulator in xp, not from Go.
- Other sandboxes of this kind were not tested.

**Also searched as:** sigaltstack · `SECCOMP_RET_TRAP` · sigtrampgo
