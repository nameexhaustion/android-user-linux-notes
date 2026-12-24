---
devices: [LDY-AN00]
component: Honor App Twin
status: observed
---

# Installing an APK fails with a signature mismatch on Honor although the app was uninstalled (App Twin)

📱 Honor LDY-AN00 · MagicOS

- **Symptom:** you uninstall an app from the home screen and install a build with another signing key.
  Android refuses it because the signatures don't match.
- **Cause:** App Twin keeps a second copy of the app under a separate user, number 128. Uninstalling from the home
  screen removes only your own copy, so Android still knows the app and its old signature.
- **Fix:** none known.
  - **Workarounds for users:** run `adb uninstall <package>`, which removes the app for every user. This also deletes the
    twin's data.

## What to do

1. If you need anything from the twin, open it and save that first.
2. Run `adb uninstall <package>`.
3. Install the new build.

## How to check

```sh
adb shell dumpsys package <package> | grep -E 'User [0-9]+:'
```

A leftover shows as a line with `installed=false` and a real number for `ceDataInode`, which means that data for
that user still exists.

## Tested on

- 📱 LDY-AN00 on 24 October 2026, with App Twin on for the app. Whether the install succeeded right after
  `adb uninstall` wasn't noted.
- Turning App Twin off in Settings may remove the copy as well. It wasn't tried.

**Also searched as:** `INSTALL_FAILED_UPDATE_INCOMPATIBLE` · signatures do not match · user 128 · cannot install after uninstall · Magic8 Pro Air
