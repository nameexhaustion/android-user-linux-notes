---
component: Android Settings, "Clear storage"
status: observed
---

# "Clear storage" in Android's settings deletes a whole Linux installation

Android · any app that keeps a Linux system or other large user data

- **Symptom:** someone wants to free some space, taps **Clear storage** for a terminal or Linux app, and loses the
  installed system with every file in its home folders.
- **Cause:** that button deletes all of an app's private data, also while programs in it are running. Settings can't
  tell the user what the app keeps there.
- **Fix:** in the app: name an activity in `android:manageSpaceActivity`. Settings then shows **Manage space** and
  opens that activity instead.
  - **Workarounds for users:** use **Clear cache**, or free space from inside the Linux system. Copy your files out before you
    clear the storage.

## What to do

1. In the manifest, add `android:manageSpaceActivity=".ManageSpaceActivity"` to `<application>`.
2. Declare the activity with `android:exported="false"`. Settings runs as the system and can open it anyway. If you
   export it, any app can open your delete screen.
3. Offer **Clear cache** first, and say what it keeps.
4. Put **Delete everything** behind a second question that names what is lost. Then call
   `ActivityManager.clearApplicationUserData()`, which stops the app before it deletes the data.

**Backups have a related trap.** Android's backup and the transfer to a new device don't carry extended attributes
or hard links. If your Linux files depend on them, a restored copy is broken. Exclude the tree in
`android:dataExtractionRules`, under both `<cloud-backup>` and `<device-transfer>`:

```xml
<exclude domain="file" path="." />
```

This leaves out all of `files/`. Tell users to copy their own files another way.

## Tested on

- xp uses both since October 2026. The tests weren't recorded with a device or Android version, and a restore from a
  backup wasn't tried.
- Uninstalling the app still deletes everything.

**Also searched as:** Clear data · rootfs
