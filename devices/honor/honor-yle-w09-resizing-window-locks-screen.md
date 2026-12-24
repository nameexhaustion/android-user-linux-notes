---
devices: [YLE-W09]
component: MagicOS SystemUI, floating windows
status: observed
---

# Resizing a floating window shows the lock screen after the display density was changed

▤ Honor YLE-W09 · Android 16 (MagicOS 10) · PC mode

- **Symptom:** you resize a floating window on the tablet's own screen, and the lock screen appears. It
  happens at every resize, and still does after a restart.
- **Cause:** MagicOS keeps two records of the display density. When they disagree, its system interface
  (SystemUI) crashes while it works out the window's new size.
- **Fix:** none known.
  - **Workarounds for users:** try setting the display size back to its default in MagicOS's own Settings. This wasn't
    tested.

## What to do

- **Change the display size only in Settings,** and set it back there too.
- **`adb shell wm density reset` doesn't help.** It leaves both records as they are, and adb isn't allowed to
  write them.
- **Until it is fixed,** resize windows on a connected monitor. MagicOS uses other code there.

## How to check

```sh
adb shell 'getprop persist.sys.dpi; getprop persist.sys.realdpi'
adb shell dumpsys dropbox --print system_app_crash
```

The tablet had 400 in the first and 340 in the second while its screen ran at 400. The crash report names
`SteplessTaskAlgorithm.calcDefaultFreeFormBounds` with a `NullPointerException`.

## Tested on

- One YLE-W09 on 16 November 2026. What had written 340 isn't known.
- That Settings repairs it is expected, because its display size option writes these values. It wasn't tried.
- The monitor advice comes from reading the system's code, not from a test.

A density override has [another effect on this tablet](honor-yle-w09-density-override-clips-dock.md): the
dock is cut off and apps are pushed up.

**Also searched as:** SystemUI crash
