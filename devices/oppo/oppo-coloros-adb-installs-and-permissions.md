---
devices: [CPH2343, PKM110]
component: ColorOS limits on adb and app installs
status: workaround-tested
---

# adb can't grant permissions on ColorOS, and installs wait for a tap on the phone

📱 OPPO CPH2343 · Android 13 (ColorOS 13)<br>
📱 OPPO PKM110 · Android 16 (ColorOS 16)

- **Symptom:** `adb shell pm grant` is refused on the CPH2343. An `adb install` waits until you confirm something
  on the phone.
- **Cause:** ColorOS doesn't let the adb shell change app permissions. Its installer and Google Play Protect
  each add a question of their own.
- **Fix:** none known. No way to skip the install questions was found.
  - **Workarounds for users:** answer on the phone. For the permissions, ColorOS has a developer option that may lift the
    limit (not tried here).

## What to do

- **Permissions, not tried here:** in Developer options, turn permission monitoring off. The manual of
  Shizuku, an app that depends on adb's permissions, gives this for OPPO and OnePlus phones.
- **Permissions, tried:** open the app and tap **Allow** when it asks. A test script can find the button with
  `adb shell uiautomator dump`, which lists where each button is on the screen.
- **"App scan recommended" (Play Protect):** tap **Install without scanning**. ColorOS then asks for your
  fingerprint or PIN, so a script can't do this for you.
- **ColorOS's install guide (PKM110):** go through it once. It came up for the first install of a new app, not
  for updates.

## How to check

`adb shell pm grant <package> android.permission.POST_NOTIFICATIONS` prints an error if ColorOS refuses it.

If an install hangs, look at the phone's screen. `com.oplus.appdetail` in `adb shell dumpsys activity activities` is
ColorOS's install guide.

## Details

Play Protect asked for an app signed with a key it hadn't seen. On the CPH2343 it asked again for every update,
because each one was a new file.

If the install still doesn't go on after you answer, the installer may be
[frozen in the background](../honor/honor-magicos-freezes-running-app.md). That page has the check and the way out for
the CPH2343.

## Tested on

- CPH2343 on 7 October 2026: permissions and Play Protect. Installing with Play Protect turned off wasn't tried.
- PKM110 in November 2026: the install guide only. Whether ColorOS 16 refuses `pm grant` wasn't recorded.

## References

- Shizuku: [user manual](https://shizuku.rikka.app/guide/setup/), "the permission of adb is limited"

**Also searched as:** pm revoke · adb install hangs · Reno13
