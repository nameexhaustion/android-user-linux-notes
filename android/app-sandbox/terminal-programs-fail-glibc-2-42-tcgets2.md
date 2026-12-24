---
devices: [CPH2343]
component: Android's SELinux ioctl list for app terminals
status: workaround-tested
---

# Terminal programs don't recognise their terminal with glibc 2.42 or later: ioctl TCGETS2 is refused

📱 OPPO CPH2343 · Android 13 (ColorOS 13) · Snapdragon 695 · Adreno 619

- **Symptom:** in a Linux distribution running inside an Android app, programs that read the terminal's
  settings with glibc's `tcgetattr` fail once the distribution has glibc 2.42 or later.
- **Cause:** from 2.42, glibc's `tcgetattr` uses the ioctl `TCGETS2`. Android's SELinux policy lists the
  ioctls an app may use on its own terminals, and only the older `TCGETS` is among them.
- **Fix:** in the app that hosts the distribution: answer `TCGETS2` with `TCGETS`, and the `TCSETS2` family
  with `TCSETS`.
  - **Workarounds for users:** choose a distribution with glibc 2.41 or older (not tried).

## What to do

**If you develop such an app,** translate these four calls:

| Refused | Use instead |
|---|---|
| `TCGETS2` | `TCGETS`, then fill in `c_ispeed` and `c_ospeed` from the speed bits in `c_cflag` |
| `TCSETS2`, `TCSETSW2`, `TCSETSF2` | `TCSETS`, `TCSETSW`, `TCSETSF` |

`struct termios2` is `struct termios` with the two speeds added at the end. An arbitrary speed (`BOTHER`)
has no form in the old structure. For a pseudo-terminal the nearest standard speed is good enough.

If a seccomp filter of your own limits `ioctl` numbers, allow `TCGETS2` there too: in glibc 2.43 `isatty`
uses it.

**If you use one,** choose a distribution release with glibc 2.41 or older until the app
translates the call. This follows from the cause and wasn't tried. `ldd --version` shows the version.

## How to check

```sh
strace -e trace=ioctl stty -a
```

With this fault, `TCGETS2` fails on a terminal where `TCGETS` works.

## Tested on

- 📱 OPPO CPH2343, in September 2026, with Ubuntu 26.04 programs run by xp. With the
  translation above, shells, job control, `htop` and `sudo` work there.
- Android's main branch still listed `TCGETS` without `TCGETS2` on 22 December 2026. Termux's proot already
  translates `TCGETS2`. Other apps weren't checked.

## References

- Android's [list of terminal ioctls for apps](https://android.googlesource.com/platform/system/sepolicy/+/refs/heads/main/public/ioctl_macros)
  (`unpriv_tty_ioctls`).
- Termux's proot: [commit 6fa36f7b](https://github.com/termux/proot/commit/6fa36f7b4405dc08efc87139c0d926a3a3f98fd0), October 2025, turns
  `TCGETS2` into `TCGETS`, after [a report with Ubuntu 25.10](https://github.com/termux/proot-distro/issues/561).

**Also searched as:** not a tty · 0x802c542a
