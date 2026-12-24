---
devices: [CPH2343, TB336FU, TB710FU]
component: Android's seccomp filter for apps
status: reproduced
---

# Linux programs die with SIGSYS ("Bad system call") in an Android app: openat2, accept, clone3 and others

📱 OPPO CPH2343 · Android 13 (ColorOS 13) · Snapdragon 695 · Adreno 619<br>
▤ Lenovo TB336FU · Android 15 (ZUI 17) · MediaTek MT6835 · Mali-G57<br>
▤ Lenovo TB710FU · Android 16 (ZUXOS 1.5) · Snapdragon 8 Gen 3 · Adreno 750

- **Symptom:** a program is killed by SIGSYS, often at start. It may work on another phone, or on the same
  phone when you start it through `run-as`.
- **Cause:** Android filters the system calls of apps. A forbidden call raises SIGSYS instead of returning
  `ENOSYS`, so a program that would fall back to an older call never gets the chance.
- **Fix:** in an app that hosts Linux programs: catch SIGSYS and return `-ENOSYS`. In your own code: use the
  older call.

## What to do

| Call | Seen refused on | Use instead |
|---|---|---|
| `openat2` | CPH2343, TB336FU | open the path one component at a time with `openat` and `O_NOFOLLOW` |
| `accept` | TB710FU | `accept4` with flags 0. glibc's `accept()` makes the refused call on arm64 |
| `faccessat2` | CPH2343 | `faccessat` |
| `clone3` | CPH2343 | `clone` |
| `rseq`, `set_robust_list` | CPH2343 | nothing: treat them as missing |
| `setgid`, `setgroups`, `setresgid` | CPH2343 | nothing: an app can't change its groups |
| `mount`, `umount2`, `chroot` | Android's list, read in source | [emulate them](containers-flatpak-fail-no-namespaces-mount-fuse.md) |

- **To test for a call at run time,** make it in a child process, or with a SIGSYS handler installed. A
  plain call that looks for `ENOSYS` ends your program.
- **To host programs you can't change,** install a SIGSYS handler that writes `-ENOSYS` to the return
  register. That is enough for `clone3`, `rseq` and `set_robust_list`. For `accept`, make the `accept4`
  call in its place, because programs don't expect `accept` to be missing.
- **Don't make a refused call inside the handler.** `SIGSYS` is blocked there, so the kernel ends the program at
  once with exit status 159. This happened with `kcmp`, which systemd 259 calls on kernels before 6.10. Test
  calls such as `kcmp`, `process_vm_readv` and `pidfd_open` once at the start, and return `ENOSYS` yourself.
- **Test from the app itself.** On the TB336FU, a program started with `run-as` had no filter at all, and
  `openat2` worked there.

## How to check

```sh
strace -f <program>
```

The last call before the line `--- SIGSYS {…} ---` is the refused one. Its number is also in the signal's
`si_syscall` field.

## Details

**It depends on the Android build.** The same test program called `openat2` from an app's process:

| Device | Android | Kernel | `openat2` |
|---|---|---|---|
| OPPO CPH2343 | 13 | 5.4.254 | SIGSYS |
| Lenovo TB336FU | 15 | 5.15.149 | SIGSYS |
| Samsung SM-S731B | 17 | 6.1.162 | works |

On x86-64 emulators with Android 15 and 16, `rseq`, `openat2` and `faccessat2` raised SIGSYS, and `clone3`
returned `EINVAL`.

**Where the list comes from.** Android builds the filter from the calls its own C library uses, plus a few
additions. On 22 December 2026 the main branch listed `accept4` but not `accept`, `openat2`, `faccessat2`,
`rseq` or `set_robust_list`. It did list `clone3`, so a newer Android may allow that one.

**What the handler costs.** One round trip through it took 1.4 µs on the CPH2343.

## Tested on

- The devices above, from September to November 2026. Not every call was tried on every device.
- The crash inside the handler was seen on an OPPO PKM110 with Android 16, 12 November 2026.
- The `openat2` test ran in a small test app that targets API level 35. The other calls were seen while xp
  ran Ubuntu programs, or in its test program.

## References

- Android's lists: [calls of its C library](https://android.googlesource.com/platform/bionic/+/refs/heads/main/libc/SYSCALLS.TXT),
  [additions for all processes](https://android.googlesource.com/platform/bionic/+/refs/heads/main/libc/SECCOMP_ALLOWLIST_COMMON.TXT)
  and [calls blocked for apps](https://android.googlesource.com/platform/bionic/+/refs/heads/main/libc/SECCOMP_BLOCKLIST_APP.TXT).
- Bun: [issue 39060](https://github.com/oven-sh/bun/issues/39060) reports the same crash of `bun install`, from `openat2` and `fchmodat2`.

**Also searched as:** `SYS_SECCOMP` · `runas_app`
