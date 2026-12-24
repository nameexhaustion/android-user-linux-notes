---
devices: [YLE-W09]
component: Android MediaProjection
status: observed
---

# Sharing the entire screen shows the tablet instead of the extended monitor

▤ Honor YLE-W09 · Android 17 (MagicOS 11)

- **Symptom:** with a monitor in Extend mode, a share of the entire screen shows the tablet's own screen,
  not the desktop on the monitor.
- **Cause:** an app can ask Android only for the default display. In Extend the monitor is a separate
  display.
- **Fix:** in the app: let the user choose what to share, instead of asking for the default display.
  - **Workarounds for users:** on this tablet, choose the monitor in Android's share dialog. Mirror mode also works,
    because both screens then show the default display.

## What to do

- **When you write the app:** let the user choose. The public
  [MediaProjection API](https://developer.android.com/media/grow/media-projection) offers the user's
  choice or the default display, and no way to name another one.
- **When you share:** open the dialog on the tablet's screen and pick the monitor there.

## How to check

Run `adb shell dumpsys media_projection` while sharing and compare the source display's number with
`adb shell dumpsys display`.

| MagicOS mode | The monitor shows | A share of the default display shows |
|---|---|---|
| Mirror | The default display | What the monitor shows |
| Extend | Its own desktop | The tablet |
| External display only | The default display | What the monitor shows |

## Tested on

- The monitor choice was confirmed in Extend, and the picture showed the right content. For a monitor of
  1920 × 1080 the app received 1920 × 1228 pixels; why is unknown.
- The table follows from the display numbers in each mode and Android's
  [service source](https://android.googlesource.com/platform/frameworks/base/+/refs/heads/main/services/core/java/com/android/server/media/projection/MediaProjectionManagerService.java).
- Whether other makers' share dialogs offer the monitor was not checked.

**Also searched as:** createConfigForDefaultDisplay · screen sharing · second screen · USB-C monitor
