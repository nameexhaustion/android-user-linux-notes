---
devices: [YLE-W09, LDY-AN00]
component: MagicOS PC mode and projection settings
status: observed
---

# An app can't tell PC mode, Mirror or Extend apart on Honor's MagicOS: Android's usual signals don't change

▤ Honor YLE-W09 · Android 17 (MagicOS 11.0.0.108), with a 1920 × 1080 monitor<br>
📱 Honor LDY-AN00 · Android 17 (MagicOS 11)

- **Symptom:** your app takes the tablet for an ordinary full-screen tablet although PC mode is on, or it misses
  the change from Mirror to Extend.
- **Cause:** MagicOS keeps both states in settings of its own. Android's windowing mode for the tablet's screen
  stays full screen, and no display is added or removed.
- **Fix:** in the app: read Honor's settings, listed below.

## What to do

| Question | Setting | Values |
|---|---|---|
| Is PC mode on? | `Settings.Global` `is_hn_desktop_mode` | 1 on, 0 off, missing on the phone |
| What does the monitor show? | `Settings.Secure` `external_display_mode` | 0 Mirror, 1 Extend, 2 External display only |
| Gestures or buttons? | `Settings.Secure` `navigation_mode` | 105 gestures; 202 or 212 three buttons |

- Treat a missing `is_hn_desktop_mode` as "not PC mode".
- Register a `ContentObserver` for the setting, or a `DisplayListener` for the monitor. Handle **changed** events,
  not only added and removed ones.
- For the navigation, read the hundreds digit when the value is 100 or more: 1 means gestures and 2 means
  buttons. Android itself uses 2 for gestures.

**Don't use these:** `mirror_built_in_display` is 1 in all three projection modes, and `selected-proj-mode` is always 0.
`config_navBarInteractionMode` doesn't tell the navigation type here.

## How to check

```sh
adb shell settings get global is_hn_desktop_mode
adb shell settings get secure external_display_mode
```

## Details

**The two settings move together** while a monitor is connected. Choosing Extend turns PC mode on, and leaving PC mode
switches the monitor to Mirror.

**A change of projection mode arrives in steps.** The monitor's display number stays the same.

| Change | The monitor's display | The tablet's display |
|---|---|---|
| Mirror to Extend | Can hold windows at once; about 1 s later it grows from 1920 × 1080 to 3605 × 2028 | no change |
| Extend to External display only | Can no longer hold windows, and returns to 1920 × 1080 | 0.3 s later it changes from 3000 × 1920 to 3413 × 1920 |
| External display only to Mirror | no change | Returns to 3000 × 1920 |

So don't measure the monitor right after the first event. In External display only the tablet's panel is off, although
Android still calls that display on.

**The gesture bar** still reserves 56 pixels at the bottom as a `tappableElement` inset. Android's own gesture bar
reserves none.

**Full-screen video on the monitor** can't be recognised this way. The monitor has no system bars that could hide,
and the settings, the window mode and the window's size were the same with the video full screen and without.

## Tested on

- ▤ YLE-W09 between 30 November and 14 December 2026. The video comparison was made with one app on 5 December.
- xp, an ordinary app, reads `is_hn_desktop_mode` in this way, and what it does in PC mode was checked on the tablet.
  `external_display_mode` was read only through adb and from a helper started over adb.
- PC mode without a monitor wasn't checked. The phone was checked only for the missing setting.

**Also searched as:** canHostTasks · `navigation_mode 105` · gesture navigation · desktop mode · full-screen video detection
