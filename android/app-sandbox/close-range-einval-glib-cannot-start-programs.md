---
devices: [CPH2343]
component: close_range on Android's 5.4 kernel
status: workaround-tested
---

# "Failed to close file descriptor for child process": close_range returns EINVAL on an Android 5.4 kernel

📱 OPPO CPH2343 · Android 13 (ColorOS 13), kernel 5.4.254 · Snapdragon 695 · Adreno 619

- **Symptom:** programs that use GLib can't start other programs. An Xfce session starts none of its
  parts, and each attempt logs `Failed to close file descriptor for child process`.
- **Cause:** Linux 5.4 has no `close_range`, but the call returns `EINVAL` here instead of `ENOSYS`. GLib
  falls back to closing descriptors one by one only on `ENOSYS`.
- **Fix:** in an app that hosts Linux programs: turn that `EINVAL` into `ENOSYS`. In a program that calls
  `close_range`: treat `EINVAL` like `ENOSYS`.

## What to do

- **In a host app,** intercept `close_range` and return `ENOSYS` for arguments that a kernel with the call
  would accept. Keep `EINVAL` for bad ones, such as a first descriptor above the last.
- **In a program,** treat `EINVAL` from `close_range` like `ENOSYS`, and close what `/proc/self/fd` lists.
  glibc and CPython have the same fallback as GLib and also wait for `ENOSYS`.

## How to check

Call `close_range(1000, 1000, 0)`. A kernel that has the call returns 0. With this fault it returns -1 with
`EINVAL`.

## Tested on

- 📱 OPPO CPH2343, in September 2026, with Ubuntu programs run by xp.
- Whether the `EINVAL` comes from this phone's kernel or from Android's filter for apps isn't known.
  Emulators with Android 15 and 16 have the call and accept it.

## References

- GLib: [issue 3344](https://gitlab.gnome.org/GNOME/glib/-/issues/3344), closed, has the same message in Termux on kernel
  5.4. GLib's main branch now accepts `EINVAL` too when it marks descriptors close-on-exec, but not when it closes them.

**Also searched as:** `g_spawn` · xfce4-session
