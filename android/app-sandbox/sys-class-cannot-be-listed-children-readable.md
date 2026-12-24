---
devices: [YLE-W09]
component: Android's access rules for /sys
status: workaround-tested
---

# Listing /sys/class, /sys/module or /sys/bus gives "Permission denied" in an app, but known paths inside open

▤ Honor YLE-W09 · Android 17 (MagicOS 11)

- **Symptom:** hardware monitors, `udevadm trigger` and similar tools find no devices inside an Android app.
- **Cause:** Android doesn't let an app list these three folders. It still lets the app open some of the entries by
  name.
- **Fix:** in the program: open the paths you know, such as `/sys/class/thermal`, without listing the parent first.

## What to do

- **Try the full path before you give up.** On the YLE-W09, listing `/sys/class` failed, while
  `/sys/class/thermal` listed 125 entries and its cooling devices could be read.
- **Treat each entry separately.** One readable folder doesn't mean that the next one is.
- **If you host Linux programs,** answer a refused listing with the names you know, and pass everything else to the
  real folder. Don't replace the whole folder with your own: that hides the entries that work.

## How to check

As the app:

```sh
ls /sys/class            # Permission denied
ls /sys/class/thermal    # lists its entries
```

## Tested on

- ▤ Honor YLE-W09, 17 December 2026. The three folders were also refused with `run-as`, that is, without xp between the
  program and Android. Other devices weren't checked, and their makers may allow other entries.
- xp answers with the names it knows since 18 December 2026. Its test programs could then list both `/sys/class` and
  `/sys/module` on this tablet.

**Also searched as:** EACCES
