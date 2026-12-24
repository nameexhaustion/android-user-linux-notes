---
devices: [PKM110]
component: Linux seccomp filters
status: timing-tested
---

# System calls get slower with every seccomp filter, and a rule on arguments turns the kernel's shortcut off

📱 OPPO PKM110 · Android 16 (ColorOS 16), kernel 6.1 · Dimensity 8350

- **Symptom:** a program in a sandbox, or several sandboxes deep, makes system calls at half the speed or less.
- **Cause:** filters add up: a process keeps every filter it inherited, and the kernel runs all of them at each call.
  It skips them only for calls that all filters allow by number alone. One rule that looks at an argument ends that
  for its call.
- **Fix:** in the sandbox or launcher: add a filter once per process tree, not at every program start, and keep frequent
  calls free of rules on arguments.

## What to do

1. **Count the filters** of a slow process: `grep Seccomp_filters /proc/<pid>/status`.
2. **Don't add the same filter again** in a child. It inherits the parent's.
3. **Allow frequent calls by number alone:** `read`, `write`, `futex`, `epoll_wait` and the like. Put rules on arguments
   only on rare calls.
4. **Merge filters rather than shortening them.** The length hardly matters: 128 more instructions cost about 24 ns.

## Details

`fcntl(F_GETFL)`, five runs of one million calls:

| Filters | Time per call |
|---|---:|
| None | 234 ns |
| One that allows the call by number (shortcut) | 267 ns |
| One with a rule on an argument | 344 ns |
| Two of those | 416 ns |
| Four of those | 557 ns |

So each filter that has to run costs 72 to 77 ns more. With four filters, a `write` took 556 ns. With the repeated ones
removed, it took 254 ns.

The shortcut exists since Linux 5.11. The kernel works out beforehand which calls a filter always allows. It gives up
on a call as soon as the filter reads anything but the call's number and the architecture.

## Tested on

- 📱 OPPO PKM110, 19 November 2026.
- ▤ Lenovo TB336FU: removing repeated filters saved about 105 ns per call at the same depth.
- Both have ARM processors. On others the times differ, and the rule should be the same.

## References

- `seccomp_is_const_allow` in Linux's [kernel/seccomp.c](https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/kernel/seccomp.c)
- [Seccomp BPF](https://docs.kernel.org/userspace-api/seccomp_filter.html) in the Linux documentation

**Also searched as:** `SECCOMP_RET_ALLOW`
