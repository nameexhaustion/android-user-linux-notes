---
devices: [YLE-W09, CPH2343, TB336FU]
component: Android SELinux rules for the adb shell
status: workaround-tested
---

# `ln` says "Permission denied" in /data/local/tmp

▤ Honor YLE-W09 · Android 17 (MagicOS 11)<br>📱 OPPO CPH2343 · Android 13 (ColorOS 13)<br>▤ Lenovo TB336FU · Android 15 (ZUI 17)

- **Symptom:** in `adb shell`, `ln a b` fails in `/data/local/tmp` with "Permission denied", although you can
  create and delete files there. Scripts that use a hard link as a lock fail.
- **Cause:** Android doesn't let the shell user create hard links there.
- **Fix:** in the script: use `mkdir` for the lock instead.

## What to do

To let exactly one of several scripts win:

```sh
if mkdir lock.d 2>/dev/null; then
    echo "I have the lock"
    # do the work, then:
    rmdir lock.d
fi
```

Only one `mkdir` can create the folder. A script that is killed leaves it behind, so remove an old one yourself.

Don't use `mv -n` for this. It keeps an existing file, but Android's version looks for the file first and moves afterwards, so
two scripts can both win.

## Tested on

- 4 December 2026: `ln` failed on all three devices. The `mkdir` lock wasn't run on them.
- How `mv -n` works was read in the source of Android 17's toybox.

**Also searched as:** lock file
