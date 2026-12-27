[Field guide](../README.md) / [Projects](README.md)

# FEX: patches and faults

xp runs x86 programs such as Chrome, Slack and Discord with [FEX](https://github.com/FEX-Emu/FEX).
This page covers selected changes to FEX-2612 (`76adaa0f69d5`) and its bundled range-v3 library.

> **This page describes faults. It doesn't offer code.** FEX's
> [CONTRIBUTING.md](https://github.com/FEX-Emu/FEX/blob/main/CONTRIBUTING.md) allows no AI-generated code
> contributions, and most of these patches were written with AI help. They aren't published here and shouldn't be
> submitted. What is useful to FEX is the fault, the place and the evidence, for someone to write a fix of their own.

**"Not upstream"** means that FEX's main branch at `6fa382e582db` (2026-12-20) still had the same code when it was read on
2026-12-22. Nothing was run on it, and issues and pull requests weren't searched for reports of the same faults.

## Starting programs and finding files

| What goes wrong | Where | What the patch changes | State |
|---|---|---|---|
| [x86 Chrome starts the ARM64 Chrome](../linux/fex-and-wine/fex-x86-chrome-starts-arm64-chrome.md) when it runs `/proc/self/exe` and an ARM64 program has the same path | `ExecveHandler`, `Syscalls.cpp` | Looks the program's path up in the root filesystem first, as for any other `execve` | Not upstream |
| [Programs don't find their own libraries](../linux/fex-and-wine/fex-app-cannot-find-its-own-library-through-link.md) when started through a symbolic link: `$ORIGIN` is wrong | `FEXInterpreter.cpp` | Resolves links inside the root filesystem as a `chroot` would. For a program opened from outside it, uses the path of the open file | Not upstream |
| [Chrome's own Vulkan loader finds no driver](../linux/fex-and-wine/fex-bundled-vulkan-loader-finds-no-driver.md), although the Vulkan thunk is on | `FileManagement.cpp` | Also applies a thunk to a library of the same file name in any other folder | Not upstream. An option would be safer, since a program may bundle its own copy on purpose |

**Tested** on Android devices with the programs named on the guide pages, using earlier FEX releases. The link handling also passed 15
test cases.

## Wayland client thunk

All in `ThunkLibs/libwayland-client`.

| What goes wrong | What the patch changes | State |
|---|---|---|
| Mesa's x86 EGL from Ubuntu 26.04 can't load, because the thunk lacks functions of libwayland 1.23 and 1.24 | Adds them, each only if the host's version has it, and `wl_fixes_interface`. The list and array helpers run as guest code. An interface the host doesn't know stays empty and no longer aborts | Not upstream |
| EGL doesn't recognise the display, so `eglInitialize` fails. The first word of `wl_display` points to the host's `wl_display_interface` | Points it to the guest's copy, in both connect functions | Not upstream |
| x86 Chrome aborts on a listener whose signature isn't in the fixed list, such as `ff` for tablet tool motion | Builds a generic call by the number of arguments, up to 12, for x86-64 only. Empty entries in a listener stay empty | Not upstream |

**Tested** with x86 EGL programs and x86 Chrome in xp.

## Memory of the translated-code cache

With x86 Chrome, FEX's records about translated blocks took more memory than the translated code. These four changes
build on each other. They are in `LookupCache.h`, `LookupCache.cpp`, `CodeCache.cpp` and `Core.cpp`.

| What costs memory | What the patch changes | FEX's heap in use | State |
|---|---|---|---|
| Each block has a heap list of the guest pages its code came from | Stores one page, or a run of pages, within 8 bytes. Uses the heap only for the rest | 495 → 335 MB | Not upstream |
| Each thread has its own index from pages to blocks, which repeats the shared one | Drops it. An invalidation takes the blocks from the shared index and clears those from each thread | 335 → 265 MB | Not upstream. **Has a known fault, see below** |
| The list of blocks doubles and is copied when it grows | Uses a map made of 4 KiB segments | 265 → 212 MB | Not upstream |
| Each link between blocks is a 56-byte tree node, kept until the whole cache is cleared | Groups links by destination, stores a single one within 8 bytes, and frees the rest with the destination | Measured separately: about 120 MB less in total | Not upstream |

**A fault in the second change, fixed since:** FEX also keeps a stack of predicted return addresses for each thread, when Multiblock
is on. The first version cleared it only if a removed block was still in that thread's lookup cache. A block can have left that
cache, or the thread can have entered it only through a link. A return then ran the old translation of code that had since
changed: a test failed in 20 of 20 runs. Clearing the stack whenever any block is removed passed 20 of 20. By reading, FEX's own
code has a narrower form of this: a thread that entered the block only through a link made by another thread.

**Measured** with x86 Chrome on FEX-2610, on an ARM64 Linux virtual machine. All four together lowered Chrome's memory (PSS) by 14% when idle
and by 21 to 24% in use. JavaScript speed didn't change beyond the noise. The fix above came later and isn't in these numbers.

## Code rewritten while another thread runs it

| What goes wrong | Where | What the patch changes | State |
|---|---|---|---|
| A thread keeps running the old translation after another thread has rewritten the code | `ContextImpl::CompileCode`, `Core.cpp` | After write-protecting the page, compares the code with the bytes that were translated, and translates again if they differ | Not upstream |
| The same, when one page of code is mapped at several addresses | The invalidation code | Removes the blocks of every mapping before it makes one writable again | Not upstream |

FEX reads the guest code first and write-protects its page afterwards. A write in between raises no fault, so the old block stays
until the next write to that page. No real program has been seen to hit this.

**Tested** on an ARM64 Linux virtual machine, with one thread that loops over a function while another rewrites it. In the main
series, 56 of 8,000 rewrites were missed with Multiblock off, and 82 of 3,000 with it on. With the fix, none were. The rate depends
on the machine's load. One later series on a busy machine still had 9 misses in 8,000 with the fix, against 14 without it. They
aren't explained, so a gap in the fix can't be ruled out.

**Cost:** Chrome started about 2.9% slower (20 runs, 95% interval 0.6 to 5.5%). Storing to code that four threads are running took
about 21% longer.

## Generated code

Both in `OpcodeDispatcher.cpp` and `OpcodeDispatcher.h`.

| What costs time | What the patch changes | State |
|---|---|---|
| A 32-bit `lea` is computed in 64 bits, then cut with an extra `mov` | Computes it in 32 bits, which already clears the upper half | Not upstream |
| Every RIP-relative access builds its full 48-bit address again, in 3 to 4 instructions | Keeps up to four addresses per block and reaches nearby ones, from 256 bytes before to 32 KiB after, with an offset | Not upstream |

Either one changes the generated code, so the version of the code cache's format has to go up, and the expected counts
in InstCountCI change. xp marks its cache format as its own, which is only for xp.

**Measured** on FEX-2610, three runs each: a JavaScript test that uses many constants went from 944–961 to 902–911 ms.
V8's `sin` went from 251 to 223 instructions. Other tests didn't change.

## Building

| What goes wrong | Where | What the patch changes | State |
|---|---|---|---|
| Thunks can't be cross-compiled: the build runs the generator it has just built for the target | The thunk CMake files | Accepts a generator built beforehand, with flags for the target and its system root. Makes the 32-bit guest thunks optional | Not upstream |
| **range-v3:** newer CMake versions warn about its old minimum version | The bundled range-v3's `CMakeLists.txt` | Raises the minimum | Fixed on range-v3's main branch by [78980bf7](https://github.com/ericniebler/range-v3/commit/78980bf7), not in a release |
| **range-v3:** warns about an unknown build type if it is written `RELEASE` | `cmake/ranges_env.cmake` | Accepts it in capitals | Same code on range-v3's main branch. It may be for the parent project to change |

## Only for xp

- **Some paths never come from the root filesystem:** `/proc`, `/dev`, `/run`, home folders, and files such as
  `/etc/passwd`. xp's root filesystem keeps [empty folders there](../linux/fex-and-wine/fex-empty-proc-breaks-chrome-in-x86-rootfs.md)
  that would hide the real ones.
- **SIGSYS is never blocked on the host** (`SignalDelegator.cpp`). xp handles trapped system calls with this signal, and
  blocking it makes the kernel kill the program. Others who run FEX under such a supervisor need the same. The code around it has
  changed on main.
- **`RLIMIT_AS` and `RLIMIT_DATA` are reported to the program but not applied.** Chrome's sandbox lowers them, and FEX's own
  reservations count towards them, so V8 fails to reserve its code range. The problem is general. FEX has started to solve it
  by reserving less.
- **FEXServer uses socket files.** Two Android apps can
  [collide over the same abstract socket name](../linux/fex-and-wine/fex-programs-exit-at-start-fexserver-socket.md).
  Clients try a socket beside the server lock first, so they can still connect after someone empties `/tmp`.
  The socket in `/tmp` remains a fallback. When several programs start together, clients retry every 10 ms
  while the server starts.

## Room for the native stack

When choosing fixed addresses for guest memory, leave room for the emulator’s native stack to grow.

On the Lenovo TB522FU, an x86-64 program could map memory at a fixed address where FEX's own ARM64 stack
might need to grow. On 27 December 2026, a test build rejected the same mapping and passed the stack
placement checks. Parsec sometimes hung before opening a window. Both builds could open one, and the
cause of the hang remains unconfirmed. Upstream wasn't checked for this fault.
