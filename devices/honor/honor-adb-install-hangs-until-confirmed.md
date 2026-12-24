---
devices: [LDY-AN00]
component: Honor's package installer
status: workaround-tested
---

# adb install hangs on an Honor phone until you confirm two prompts on its screen

📱 Honor LDY-AN00 · MagicOS

- **Symptom:** `adb install` prints nothing more and doesn't finish. There is no error.
- **Cause:** Honor's installer is waiting for you on the phone's screen, with one question after the other.
- **Fix:** none known.
  - **Workarounds for users:** unlock the phone and confirm both. Do this only for an app that you built or trust.
    [A developer option](#a-setting-for-install-prompts) controls such prompts, but turning it off wasn't tried.

## What to do

1. At **Apps from unknown sources**, tap **Continue**.
2. At **Not verified by Honor**, tick the acknowledgement, then tap **Install**.

The installer also offers a **Safe mode**. It was left off here, and what it changes wasn't looked at.

For unattended installs, plan for someone to tap.

## A setting for install prompts

**Settings → System & updates → Developer options → Monitor apps installed by ADB.** Its description says that it asks
for confirmation when apps are installed by adb. It is on by default.

- **It is a protection.** With it on, nobody who has reached your phone through adb can install an app unseen. If you
  turn it off, turn it on again after your work.
- **It is greyed out unless USB debugging is on.** Wireless debugging alone isn't enough.
- **It can only be changed on the phone.** Honor doesn't let adb change it.
- **Turning it off wasn't tried.** Whether it controls both of the prompts above isn't confirmed.

With the setting on, the installer may also ask for your fingerprint or PIN for an app that Honor doesn't know.

## How to check

```sh
adb shell dumpsys package <package> | grep lastUpdateTime
```

The time changes once the install has gone through.

If a file transfer or an installation stalls without a prompt on the screen,
[MagicOS may have frozen the app](honor-magicos-freezes-running-app.md) that receives it.

## Tested on

- The setting was read from Honor's Settings app and installer on the same phone, on 23 October 2026 (MagicOS 11).
- 📱 LDY-AN00 on 24 October 2026. The exact MagicOS version wasn't noted, and the wording of the prompts may
  differ in others.

**Also searched as:** adb install stuck · Performing Streamed Install · sideload · Magic8 Pro Air
