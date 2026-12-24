---
component: systemd ProtectKernelTunables=
status: fixed-upstream
fixed_in: systemd 259.12, 260.8, 261.6, 262.3 and 263
---

# A service with `ProtectKernelTunables=yes` can still write to `/sys`

Linux with systemd · seen with 259.9

- **Symptom:** a service that sets `ProtectKernelTunables=yes` finds `/proc/sys` read-only, as promised, but `/sys` is
  still writable. systemd reports no error.
- **Cause:** systemd found `/sys` already mounted, used it as it was, and skipped the step that makes it
  read-only.
- **Fix:** fixed in systemd 259.12, 260.8, 261.6, 262.3 and 263.
  - **Workarounds for users:** update systemd. Until then, `BindReadOnlyPaths=/sys` in the service closes the
    gap.

## What to do

If you can't update yet, add this to the service, unless it needs to write there:

```ini
[Service]
BindReadOnlyPaths=/sys
```

The control group files in `/sys/fs/cgroup` stay writable with it; `ProtectControlGroups=yes` is the setting for those.
**`ReadOnlyPaths=/sys` doesn't help:** it runs into the same fault. `ProtectSystem=strict` doesn't either.

A service that also sets `PrivateNetwork=yes` wasn't affected, because systemd mounts a new `/sys` for it.

## How to check

```sh
sudo systemd-run --wait --pipe --collect -p ProtectKernelTunables=yes \
  findmnt -no VFS-OPTIONS --mountpoint /sys
```

The options start with `ro` when the protection works and with `rw` when it doesn't.

## Details

The manual says that this setting makes `/sys` read-only. The setting also makes sure that `/proc`, `/sys` and `/dev`
are mounted, so systemd's list has two entries for `/sys`. It merges them, then treats the result as skipped
because a mount is already there, and never applies the read-only flag.

The fix is [Apply mount options more carefully to existing mounts](https://github.com/systemd/systemd/pull/45466). Its
description traces the fault to a change from October 2023, which is in systemd 255 and later.

## Tested on

- Ubuntu 26.04 on x86-64 with systemd 259.9 (`259.9-0ubuntu0.1`) and kernel 7.0, on 22 December 2026: `/sys` was writable. With
  `PrivateNetwork=yes` or `BindReadOnlyPaths=/sys` it was read-only.
- The fixed versions weren't run. They come from systemd's release branches.

**Also searched as:** sysfs read-only · MountAPIVFS · hardening
