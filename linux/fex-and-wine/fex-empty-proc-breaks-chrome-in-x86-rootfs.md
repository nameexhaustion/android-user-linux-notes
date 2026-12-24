---
devices: [TB710FU, PKM110]
component: FEX with an unpacked x86-64 root filesystem
status: workaround-tested
---

# x86 Chrome fails and `ls /proc` is empty under FEX

▤ Lenovo TB710FU · Android 16 · Snapdragon 8 Gen 3<br>
📱 OPPO PKM110 · Android 16 (ColorOS 16) · Dimensity 8350

- **Symptom:** under the FEX emulator, x86 programs see an empty `/proc`. Chrome's helper process dies in
  `thread_helpers.cc` because it can't open `self/task/`.
- **Cause:** the x86 root filesystem contains empty `proc`, `sys`, `dev`, `run` and `tmp` folders. FEX prefers a
  path that exists there, so they hide the real ones.
- **Fix:** in FEX: never take these paths from the x86 root filesystem.
  - **Workarounds for users:** remove those empty folders from the x86 root filesystem.

## What to do

**In FEX,** make sure that these paths never come from the root filesystem, as xp does.

**As a user,** remove the empty folders, with `ROOTFS` set to the folder FEX uses:

```sh
cd "$ROOTFS" && sudo rmdir proc sys dev run tmp
```

`rmdir` removes only empty folders. Unpacking Ubuntu's base archive creates them, so repeat this after making a
new root filesystem.

You need the folders back for a `chroot` into it, for example to run `apt`, because that is where the real
`/proc` and others get mounted. Create them before and remove them after.

## How to check

Run an x86 `ls /proc` under FEX. It should list process numbers.

## Tested on

- FEX-2610 with a root filesystem made from Ubuntu 26.04's amd64 base archive, and x86 Chrome 155, in xp.
- Ready-made FEX root filesystems and other ARM64 Linux machines were not tested.

## See also

[x86 Chrome starts the ARM64 Chrome under FEX](fex-x86-chrome-starts-arm64-chrome.md), which was the next failure
after this one.

**Also searched as:** zygote
