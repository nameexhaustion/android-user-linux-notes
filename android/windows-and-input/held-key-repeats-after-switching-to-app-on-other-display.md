---
devices: [TB522FU]
component: "Android window focus with several displays, apps that repeat keys themselves"
status: observed
---

# A held key keeps repeating after another app opens on the second display

▤ Lenovo TB522FU · Android 16 (ZUXOS 2.0), with an external display

- **Symptom:** you hold a key in a terminal, remote desktop or Linux app, and another app comes to the front on the
  other display. The key goes on repeating in the first app, even after you let go. It stops when you return.
- **Cause:** the keyboard now belongs to the other display, so the first app never gets the key's release. It isn't
  told that it lost focus either, because each display keeps a focused window of its own.
- **Fix:** in the app: release all held keys in `onTopResumedActivityChanged(false)` and `onPause`, not only when the
  window loses focus. Built and covered by automated tests, not tested on a device.
  - **Workarounds for users:** go back to the first window.

## What to do

This matters to apps that turn a press and a release into a repeating key themselves, or pass both on to another
program.

1. Remember every key that you have passed on as pressed.
2. Release them all when the window loses focus, when the activity stops being the top resumed one, and in `onPause`.
3. If a real release comes later, ignore it.
4. If several views can send keys, let only the view that sent the press release it. Otherwise a late event from the
   old view releases a key that is held in the new one.
5. Don't match a press and its release by `getDownTime()`. With overlapping keys, the release can carry a later time.

Other ways to lose a release are on
[Backspace stays held down](backspace-stays-held-and-keeps-deleting.md).

## How to check

Hold a key in the app, and open something on the other display:

```sh
adb shell am start --display <id> -a android.settings.DISPLAY_SETTINGS
```

Do the same on the app's own display to compare.

## Details

| Where the other app opened | What the first app got |
|---|---|
| Same display | The release. On a TB710FU, Android sent it with the "cancelled" flag |
| Other display | No release within three seconds, and none in the two seconds after the key was let go |

## Tested on

- TB522FU, on 26 November 2026, with a simulated hardware keyboard and a Linux test window in xp.
- ▤ Lenovo TB710FU: only the case with one display was tried.

**Also searched as:** `ACTION_UP` · key repeat · stuck key · `FLAG_CANCELED` · multi-display
