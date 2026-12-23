---
devices: [YLE-W09, TB522FU]
component: Hidden DisplayManagerGlobal listener in tools run by adb
status: workaround-tested
---

# A mirroring tool misses display changes on Android 17 because its listener mask means something else

▤ Honor YLE-W09 · Android 17 (MagicOS 11)<br>
▤ Lenovo TB522FU · Android 17 (ZUXOS 2.5)

- **Symptom:** a screen-mirroring tool started over adb doesn't notice that a display was resized, unplugged, or
  switched between mirroring and extending.
- **Cause:** the tool registers a hidden display listener with a fixed number for the events it wants. On Android 17
  the bits of that number have other meanings.
- **Fix:** in the tool: look up the event constants by name when it starts.

## What to do

This applies to tools that run through `app_process` and call the hidden
`DisplayManagerGlobal.registerDisplayListener` with a mask. Ordinary apps use `DisplayManager.registerDisplayListener`
and aren't affected.

1. By reflection, read these fields of `DisplayManagerGlobal` and combine their values:
   - `INTERNAL_EVENT_FLAG_DISPLAY_ADDED`
   - `INTERNAL_EVENT_FLAG_DISPLAY_BASIC_CHANGED`
   - `INTERNAL_EVENT_FLAG_DISPLAY_REMOVED`
   - `INTERNAL_EVENT_FLAG_DISPLAY_STATE`, if you need to know when a panel goes off
   Android's main branch has renamed the second one to `INTERNAL_EVENT_FLAG_DISPLAY_CHANGED`, so accept either name.
2. If none of them exist, the Android version is older: use the public flags of `DisplayManager`.
3. If only some exist, don't mix the two kinds. Go without a listener.
4. In every case, compare the display list yourself now and then. xp does it every 5 seconds.

## How to check

Log the listener's calls while you switch a monitor between Mirror and Extend. On the tablets named above, the
display's number stays the same, so only a "changed" event comes. A Samsung SM-S731B removes the display and adds it again under a new
number.

## Details

Up to Android 16, the mask 7 means added, changed and removed. On Android 17 the values are:

| Event | Value |
|---|---|
| Topology | 1 |
| Connection | 2 |
| Added | 4 |
| Basic change | 8 |
| Removed | 512 |

On the YLE-W09, mask 7 delivered changes in one of four runs, and two events there. Masks 15 and 63 delivered four in
each run. Why mask 7 got any isn't known.

## Tested on

- YLE-W09, 30 November 2026. With the constants looked up by name (556 here), every switch between the modes was
  reported.
- TB522FU: the same mask reported 8 of 8 switches, 0.01–0.24 s after each.
- These runs used a small test program with the same listener, not the finished tool. Android 15 and 16 weren't tried: the
  values for 16 come from its source.
