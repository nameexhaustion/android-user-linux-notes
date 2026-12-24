---
devices: [TB522FU]
component: ZUI launcher, app start from an icon
status: workaround-tested
---

# Tapping a running app's icon on the other screen restarts the app on Lenovo's ZUI

▤ Lenovo TB522FU · Android 17 (ZUXOS 2.5.10)

- **Symptom:** an app has windows on one screen. You tap its icon on the other screen, and the app starts from
  scratch. Its open windows and everything it was running are gone.
- **Cause:** ZUI's launcher force-stops the app before it starts it. It probably does so when it finds no window of
  the app on the screen where you tapped, but that is an inference.
- **Fix:** in the app: offer your own way to open it on the other screen, and save your state early. Nothing
  known stops the launcher's force stop.
  - **Workarounds for users:** tap the icon on the screen that already shows the app.

## What to do

**If you develop it:**

- Offer your own way to open the app on the other screen. Start your activity with
  `ActivityOptions.setLaunchDisplayId`. A start from inside the app doesn't go through ZUI's launcher, and the
  windows on the first screen stayed open.
- Save your state early. A force stop ends every process and service of the app at once.
- Don't rely on a hidden or empty task to prevent this. In Desk mode, an app that had only such tasks left was
  force-stopped too.

**If you use the app:** open it on the screen where its windows are, then open a new window from inside the app.

## How to check

Run `adb shell dumpsys activity exit-info <package>` afterwards. This fault leaves `reason=10` with `subreason=21`
(`FORCE STOP`), from `com.zui.launcher`.

ZUI can also end an app when you
[close one of its windows or unplug the monitor](lenovo-zui-desk-mode-closing-last-window-ends-app.md). Those leave other
reasons.

## Tested on

- **Icon on the other screen:** seen with an HDMI monitor in October 2026. The notes don't name the tablet model or
  the ZUI version.
- **Only hidden tasks left, in Desk mode:** seen once on the TB522FU, on 1 December 2026. The exit reason above is
  from this tablet.
- Starting the app on the other screen from inside it was checked with an HDMI monitor in October 2026.
- Only one app was tried, xp.

**Also searched as:** `reason=10 subreason=21` · force-stop · app restarts · external monitor
