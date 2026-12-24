---
devices: [YLE-W09]
component: Wine 11.21 built for ARM64EC, C++ exceptions
status: observed
---

# Windows programs crash in `ucrtbase` on ARM64 Wine when an error handler throws

▤ Honor YLE-W09 · Snapdragon 8 Gen 5 · Adreno 829

- **Symptom:** an x64 Windows program on ARM64 Wine ends with an access violation reading address `0x8` in
  `ucrtbase.dll`.
- **Cause:** a bug in Wine's ARM64EC build. It shows when a C++ program throws a new exception while it is still
  handling an earlier one.
- **Fix:** none known for ARM64EC.
  - **Workarounds for users:** run the affected program with x86-64 Wine under the FEX emulator.

## What to do

ARM64EC is the form of Wine that runs its own code natively and emulates only the program. x86-64 Wine under FEX
emulates Wine too, and it doesn't use the ARM64EC code that fails.

## How to check

Look for "detected collided unwind" in Wine's exception log just before the crash. The faulting function is
`_FindAndUnlinkFrame`. Debug symbols for `ucrtbase` are needed to see the name.

## Details

The list of active exception frames was already empty when `_FindAndUnlinkFrame` (`dlls/msvcrt/except.c`) walked
it, so it read through a null pointer. The caller is the cleanup that `call_catch_block4` in
`dlls/msvcrt/handler4.c` runs when an exception leaves a catch block. An empty list suggests that this cleanup ran
twice, once for each unwind. That is a likely reading, not a proven one.

Of the program's seven exceptions, six were handled, including one that was simply passed on. The seventh was a
new exception thrown inside a catch block.

A test case needs a program built with Microsoft's compiler, because llvm-mingw handles exceptions in
another way.

## Tested on

- Ogre 14.6.3's Direct3D 11 visual tests, with Wine 11.21 (`arm64ec,aarch64,i386`) and FEX-2610, in xp. Wine 10
  for x86-64 under FEX didn't crash on the same tests. Ogre caught its exception there and showed the message.
- No upstream change to this code was found on 2026-11-06. It hasn't been checked since.

**Also searched as:** `EXCEPTION_ACCESS_VIOLATION`
