---
devices: [CPH2343]
component: glycin, the image loader of GTK and gdk-pixbuf, with bubblewrap
status: workaround-tested
---

# GTK apps abort at their first icon: "Loader process exited early with status '1'"

📱 OPPO CPH2343 · Android 13 (ColorOS 13), Ubuntu 26.04

- **Symptom:** a GTK program crashes at the start, or later when it opens a dialog or its help. The log has
  `Loader process exited early with status '1'` and an assertion in `gtkiconhelper.c`, `ensure_surface_for_gicon`.
- **Cause:** GTK loads images through glycin, which runs each loader in a `bwrap` sandbox. Where `bwrap` can't work,
  glycin goes on without it, but only if it recognizes `bwrap`'s error. Here it didn't. The icon failed to load, and
  GTK stops when even its spare icon does.
- **Fix:** in the layer that runs the Linux programs: refuse `unshare` and `clone` with `CLONE_NEW…` with `EPERM`, and
  make `/proc/sys/kernel/overflowuid` and `overflowgid` readable.
  - **Workarounds for users:** put a stand-in for `bwrap` first in the program's `PATH`, as below.

## What to do

The stand-in prints an error that glycin knows:

```sh
mkdir -p ~/no-bwrap
cat > ~/no-bwrap/bwrap <<'EOF'
#!/bin/sh
echo "No permissions to create a new namespace" >&2
exit 1
EOF
chmod +x ~/no-bwrap/bwrap
PATH="$HOME/no-bwrap:$PATH" xfce4-terminal
```

glycin then prints "Glycin running without sandbox". **This removes a protection:** a harmful picture that exploits a
bug in an image loader is no longer locked in. Set the path only for the programs that need it.

From glycin 2.2 on, `GLYCIN_DISABLE_SANDBOX=i-know-the-risks` does the same without a stand-in (not tested).
Ubuntu 26.04 has 2.1.

## How to check

```sh
bwrap --unshare-all --ro-bind / / true; echo $?
```

glycin 2.1.1 goes on without the sandbox if `bwrap` is ended by SIGSYS or its error contains one of these:

- `Creating new namespace failed`
- `No permissions to create a new namespace`, or two older wordings of it
- `bwrap: setting up uid map: Permission denied`

Any other error, such as `Can't read /proc/sys/kernel/overflowuid` or `Failed to make / slave`, leads to the crash.

## Details

Two failures were seen. On a computer, a layer allowed the new namespaces but refused `mount`, and `bwrap` said
`Failed to make / slave`. On the phone, `bwrap` ended with status 1. Its message wasn't recorded. Android hides
`overflowuid` from apps, and `bwrap` reads that file before anything else, so that is the likely one.

Why `bwrap` fails in an Android app:
[no namespaces, mounts or FUSE](../../android/app-sandbox/containers-flatpak-fail-no-namespaces-mount-fuse.md).

## Tested on

- xfce4-terminal with glycin 2.1.1 in xp, 29 September 2026. The stand-in worked on the CPH2343 and on a Linux
  computer. The fix replaced it the same day.
- Docker containers and `chroot` weren't tried. A `bwrap` that fails there with an unlisted message should have the same
  effect.

## References

- glycin: [the messages it knows, 2.1.1](https://gitlab.gnome.org/GNOME/glycin/-/blob/2.1.1/glycin/src/sandbox.rs). The
  main branch had the same list on 23 December 2026.
