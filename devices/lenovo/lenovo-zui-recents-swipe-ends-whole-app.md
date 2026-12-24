---
devices: [TB336FU, TB522FU, TB710FU]
component: ZUI launcher, Recents
status: reproduced
---

# Swiping one window away in Recents ends the whole app on Lenovo's ZUI

▤ Lenovo TB336FU · Android 15 (ZUI 17)<br>
▤ Lenovo TB522FU · Android 16 and 17 (ZUXOS 2.0 and 2.5)<br>
▤ Lenovo TB710FU · Android 16 (ZUXOS 1.5)

- **Symptom:** an app has several windows. You slide one of its cards away in Recents, and the other windows disappear too,
  with everything the app was running.
- **Cause:** ZUI's launcher ends all processes of the app when one of its cards is removed, even if other windows and a
  foreground service are active.
- **Fix:** in the app: give users another way to close a window, so they don't need Recents.
  - **Workarounds for users:** don't slide away a card of an app that has other windows open. Close the window from the app itself.

## What to do

These steps are for apps with several windows, such as terminals, browsers and remote desktops.

1. Offer a window list with a close button, and a close button or shortcut in each window. Close with
   `finishAndRemoveTask()`: a window that the app closes itself doesn't end the app.
2. Save state early. `onTaskRemoved` didn't run before the app was ended.
3. Expect a half-finished restart. Android can start a new process for a window that was still open, and that
   process finds nothing of what ran before.

No manifest attribute, flag or service type that prevents this is known. Whether locking the card in Recents helps
wasn't tested.

## How to check

`adb shell dumpsys activity exit-info <package>` shows the description `Launcher_Recents_Stop_Task` with the subreason
`KILL UID`. `adb logcat -b events -s am_kill` shows it as it happens.

## Tested on

- Recorded once on the TB522FU, with Desk mode off. The app had a foreground service and a second window.
- Seen in ordinary use on the other ZUI tablets, without a recording.
- Closing the last window on a screen in Desk mode [ends the app in another way](lenovo-zui-desk-mode-closing-last-window-ends-app.md).

**Also searched as:** slide up · multi-window app closes
