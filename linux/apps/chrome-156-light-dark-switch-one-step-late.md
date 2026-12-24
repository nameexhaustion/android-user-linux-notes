---
devices: [YLE-W09]
component: Chrome 156 for Linux, light and dark mode
status: observed
fixed_in: "Chrome 158, the first tested version without the fault"
---

# Chrome 156 for Linux follows each switch between light and dark one step late

▤ Honor YLE-W09 · Android 16 (MagicOS 10), Ubuntu

- **Symptom:** Chrome starts in the right colours and ignores the first switch between light and dark. From then on it
  always shows the opposite of the system.
- **Cause:** when the setting changes, Chrome 156 redraws first and stores the new preference afterwards. It draws
  nothing after that, so each redraw uses the previous value.
- **Fix:** update. Chrome Dev 158 follows every switch.
  - **Workarounds for users:** before that, restart Chrome after a switch.

## How to check

Switch the system twice. If Chrome is wrong each time by one step, it is this fault. If it never changes at all, look
at the desktop portal instead:

```sh
gdbus monitor --session --dest org.freedesktop.portal.Desktop
```

It should print a `SettingChanged` line for `color-scheme` at each switch.

Changing the GTK theme or icon theme afterwards didn't bring Chrome 156 back in step.

## Tested on

- Google Chrome stable 156.0.8078.47 had the fault on 7 November 2026. Chrome Dev 158.0.8117.2 and Firefox Developer
  Edition followed each switch on the same system. Chrome 157 wasn't tested.
- The cause was read in Chrome's source. That a restart helps follows from Chrome starting in the right colours.
- The system was xp. Nothing in the cause depends on Android.

**Also searched as:** dark theme inverted · prefers-color-scheme
