---
devices: [CPH2343, TB710FU]
component: Chrome's sandbox on Android kernels without user namespaces
status: workaround-tested
---

# Chrome or an Electron app stops with "No usable sandbox!" in an Android app

📱 OPPO CPH2343 · Android 13 (ColorOS 13) · kernel 5.4<br>
▤ Lenovo TB710FU · Android 16 (ZUXOS 1.5) · kernel 6.1

- **Symptom:** Chrome for Linux ends at once with `No usable sandbox!`. Programs built on it, such as VS Code or
  Discord, use the same check.
- **Cause:** Chrome locks its web pages into a sandbox. It needs either user namespaces or a helper program that runs as
  root. Inside an Android app [there is neither](containers-flatpak-fail-no-namespaces-mount-fuse.md).
- **Fix:** in the app that runs the Linux programs: emulate user, process and network namespaces, `chroot`, and the
  system call filters that Chrome installs.
  - **Workarounds for users:** start it with `--no-sandbox`, only for pages and files you trust.

## What to do

**What `--no-sandbox` costs.** It turns off both layers of Chrome's sandbox: the namespaces and the system call filter.
A web page that exploits a bug in Chrome can then read and change everything your Linux user can: files, saved
passwords, SSH keys. Android still keeps it inside the app. For ordinary browsing, use a browser made for Android.

**These don't help:**

- `--disable-namespace-sandbox --disable-setuid-sandbox` ends with the same error.
- The advice in the message about AppArmor and Ubuntu 23.10. It is for computers whose kernel has user namespaces.
- Making `chrome-sandbox` setuid root. Android apps can't gain root that way.

**If Chrome says "Running as root without --no-sandbox is not supported"** instead, start it as an ordinary user first.
This check comes before the other.

**If you emulate the sandbox,** Chrome checks that:

- a process can be created in a new user namespace
- the first process in the new process namespace has the number 1
- after `chroot`, no folder is open any more
- `capget` reports no capabilities after it gave them up
- system call filters can be installed, or every process hears that they can't

## How to check

Open `chrome://sandbox`. It should say "You are adequately sandboxed". With `--no-sandbox` it says that you are not.

Firefox is no test for this. It logs that it can't create a user namespace, and carries on with less protection.

## Tested on

- Chrome 154 in xp, 29 and 30 September 2026. The error came while xp refused namespaces with `EPERM`. The devices' own
  kernels answer `EINVAL`. Chrome's source treats both as "no namespaces".
- With the emulation, Chrome started without flags on the CPH2343 and the TB710FU, and `chrome://sandbox` reported both
  layers.
- Electron apps weren't tried separately.

## References

- Chromium: [the choice and the
  message](https://github.com/chromium/chromium/blob/main/content/browser/zygote_host/zygote_host_impl_linux.cc), read
  on 23 December 2026

## See also

[x86 Chrome runs only with `--no-sandbox` under FEX](../../linux/fex-and-wine/fex-x86-chrome-sandbox-needs-seccomp.md)
has another cause.
