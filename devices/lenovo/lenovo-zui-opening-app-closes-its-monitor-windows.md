---
devices: [TB522FU]
component: ZUI Desk mode, removal of duplicate windows
status: workaround-tested
---

# Opening an app on the tablet closes its windows on the monitor in Lenovo's Desk mode

▤ Lenovo TB522FU · Android 17 (ZUXOS 2.5), Desk mode with an HDMI monitor

- **Symptom:** an app has windows on the monitor. When something opens the app on the tablet's own screen, those
  windows vanish. It also happens the other way round.
- **Cause:** ZUI treats the app's windows on the other screen as duplicates and closes them. It does this when the
  new window isn't opened from one of the app's own windows.
- **Fix:** in the app: add ZUI's own marker to the launch, or start it from an activity.

## What to do

For app developers. The fault affects starts from an overlay, a service or a receiver, and starts by another app
through a `PendingIntent`.

- **Start from an activity** where you can. ZUI then skips the check.
- **Otherwise mark the intent.** ZUI's launcher and taskbar use the same marker, a boolean extra:

  ```java
  intent.putExtra("launchedFromDesktop", true);
  ```

- **Mark every such intent,** also the ones that only bring an existing window to the front or open a permission
  page of the system. ZUI looks at the package that is launched, not at yours.
- **For a `PendingIntent`,** the app that creates it must add the extra.

A different activity class, task affinity or document URI doesn't help, because ZUI compares only the package.

**Notifications are an open question.** In ZUI's code, a start by the system UI can be checked in spite of the
marker. No tap on a notification was tested.

## How to check

Run `adb logcat -b system -b events -d` right after the windows vanish, and look for:

- `closeDuplicateTaskOnDisplay: closing task=…`
- `wm_destroy_activity` with the reason `finish-imm:close-duplicate-on-display-…`

If the app's process ended as well, see
[closing one window ends the whole app](lenovo-zui-desk-mode-closing-last-window-ends-app.md).

## Details

In one case, opening an app's settings from an overlay closed three of its windows on the monitor within 3 ms. The
settings window opened 5 ms later.

ZUI makes this check in `ActivityStarter.startActivityInner`, before Android looks for a window to reuse. That is
why bringing an existing window to the front triggers it too.

The extra isn't a documented interface, so a ZUI update may change it.

## Tested on

- Small test apps on the tablet and a monitor. Without the marker, the window on the other screen closed in both
  directions. With it, the window stayed in both directions.
- From an overlay with the marker, a window on the monitor survived three launches on the tablet.
- Other Lenovo models were not tested.

**Also searched as:** OVDesktopController · windows disappear
