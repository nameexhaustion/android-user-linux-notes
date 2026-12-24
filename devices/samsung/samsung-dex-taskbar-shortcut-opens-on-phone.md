---
devices: [SM-S731B]
component: Samsung DeX taskbar (pinned shortcuts)
status: observed
---

# A shortcut pinned to the DeX taskbar opens on the phone's screen instead of the monitor

📱 Samsung SM-S731B · Android 17 (One UI 9), DeX on a monitor

- **Symptom:** you click a pinned shortcut in the taskbar on the monitor, and its window opens on the phone.
- **Cause:** DeX starts a pinned shortcut without saying which display it belongs to. Android then uses the
  display that had the focus last, and a click on the taskbar doesn't move the focus.
- **Fix:** none known. An app can't correct this by itself.
  - **Workarounds for users:** click the DeX desktop first, which should help. Nobody tested it on purpose.

## What to do

An app can't correct this by itself: nothing in the start says which display was clicked.

**Workarounds for users:** click an empty spot on the DeX desktop, then the shortcut. This follows from the cause. In
the log, the one start that came right after the desktop had the focus did open on the monitor, but nobody tested it on purpose.

An ordinary app icon in the taskbar isn't affected, because DeX names the monitor for it.

## How to check

Run `adb logcat` and click the shortcut, then an ordinary app icon. For the icon, DeX logs a `getActivityOptions` line
with the monitor's number as `launchDisplayId`. For the shortcut there is no such line, and its `START` line has
no `bnds=`.

## Details

| Used just before the click | Where the shortcut opened |
|---|---|
| A window on the phone's screen | Phone (wrong) |
| The DeX desktop on the monitor | Monitor |

A third start, tapped on the phone's own home screen, opened on the phone as it should.

## Tested on

- SM-S731B on 10 December 2026, with the phone's screen on and a shortcut to Chrome for Linux made
  by xp. The table shows one start each, read from the log.
- Shortcuts of other apps weren't tried.

**Also searched as:** wrong screen · wrong display · startShortcut · LauncherApps · HoneySpace · Galaxy S25 FE
