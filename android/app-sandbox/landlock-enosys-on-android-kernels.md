---
devices: [CPH2343, TB336FU, TB710FU, PKM110, SM-S731B, YLE-W09]
component: Landlock in Android's kernels
status: observed
---

# Landlock is missing on most Android devices (landlock_create_ruleset: ENOSYS), even with Android 17

📱 OPPO CPH2343 · Android 13 (ColorOS 13), kernel 5.4<br>
📱 OPPO PKM110 · Android 16 (ColorOS 16), kernel 6.1<br>
📱 Samsung SM-S731B · Android 17 (One UI 9), kernel 6.1<br>
▤ Lenovo TB336FU · Android 15 (ZUI 17), kernel 5.15<br>
▤ Lenovo TB710FU · Android 16 (ZUXOS 1.5), kernel 6.1<br>
▤ Honor YLE-W09 · Android 17 (MagicOS 11), kernel 6.12: has Landlock

- **Symptom:** a program that restricts itself with Landlock runs without that protection, or refuses to start.
- **Cause:** the kernel is built without Landlock. Google's standard kernel configuration turns it on for
  `android16-6.12`, but not for 5.15, 6.1 or 6.6. The Android version doesn't tell you: a phone with Android 17 can
  have a 6.1 kernel.
- **Fix:** in the program: ask the kernel for its Landlock version at run time, and have a second way ready.

## What to do

1. Ask for the version. A negative result means that there is no Landlock:

   ```c
   int abi = syscall(__NR_landlock_create_ruleset, NULL, 0, LANDLOCK_CREATE_RULESET_VERSION);
   ```

2. Use only what that version offers.
3. Without Landlock, consider seccomp filters. `SECCOMP_RET_TRAP` was available on the four devices asked on
   1 December. Seccomp can't look at file names, so it doesn't replace Landlock's file rules.
4. Tell the user when a protection they asked for is off.

## Tested on

| Device | Android | Kernel | Landlock version | Asked on |
|---|---|---|---|---|
| ▤ Honor YLE-W09 | 17 | 6.12 | 6 | 1 December 2026 |
| 📱 Samsung SM-S731B | 17 | 6.1 | none | 1 December 2026 |
| ▤ Lenovo TB336FU | 15 | 5.15 | none | 1 December 2026 |
| 📱 OPPO CPH2343 | 13 | 5.4 | none | 1 December 2026 |
| 📱 OPPO PKM110 | 16 | 6.1 | none | 29 September 2026 |
| ▤ Lenovo TB710FU | 16 | 6.1 | none | 29 September 2026 |

All were asked from the adb shell. The YLE-W09 gave the same answer inside an app on 27 November. "None" is the error
`ENOSYS`.

## References

- [Landlock](https://docs.kernel.org/userspace-api/landlock.html) in the Linux documentation
- Google's kernel configuration, which has `CONFIG_SECURITY_LANDLOCK=y` in
  [android16-6.12](https://android.googlesource.com/kernel/common/+/refs/heads/android16-6.12/arch/arm64/configs/gki_defconfig)
  and not in
  [android15-6.6](https://android.googlesource.com/kernel/common/+/refs/heads/android15-6.6/arch/arm64/configs/gki_defconfig)
