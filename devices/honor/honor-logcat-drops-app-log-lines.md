---
devices: [YLE-W09, LDY-AN00]
component: MagicOS log settings (persist.log.tag)
status: workaround-tested
---

# An app's log lines never appear in logcat on Honor's MagicOS

▤ Honor YLE-W09 · Android 16 (MagicOS 10)<br>
📱 Honor LDY-AN00 · MagicOS

- **Symptom:** your app runs, but its own lines are missing from `adb logcat`, even with
  `adb logcat -s <tag>`.
- **Cause:** Honor sets Android's log level for all tags in the property `persist.log.tag`. On the tablet it
  is `S` (silent), which drops everything. On the phone it is `E`, which leaves only errors and worse.
- **Fix:** over adb, before you test the app: switch on each tag you need with
  `adb shell setprop log.tag.<tag> V`.

## What to do

1. Switch on every tag that the test needs, before the test starts:

   ```sh
   adb shell setprop log.tag.MyTag V
   ```

2. Save the lines while the test runs, because the main buffer on the tablet holds only 256 KB:

   ```sh
   adb logcat -s MyTag > test.log
   ```

3. After a restart, set the property again. Android's logging library also reads
   `persist.log.tag.<tag>`, which is meant to survive a restart. It wasn't tried here.

**If you log a lot,** write to a file instead. Honor also limits how fast an app may log, and most of a long
output was dropped even with its tag switched on.

## How to check

```sh
adb shell getprop persist.log.tag
adb shell getprop log.tag.MyTag
```

With this fault, the first command prints `S` or `E` and the second prints nothing.

## Details

Android looks for a level in this order and takes the first one it finds: `log.tag.<tag>`,
`persist.log.tag.<tag>`, `log.tag`, `persist.log.tag`. A setting for one tag therefore wins over Honor's
setting for all of them. The order is in
[Android's logging library](https://android.googlesource.com/platform/system/logging/+/refs/heads/android16-release/liblog/properties.cpp),
checked on 22 December 2026.

Honor's own window logs are silent in the same way until you switch on their tags.

## Tested on

- ▤ YLE-W09 on 21 October 2026: a tag that had been switched on appeared, and three others from the same app
  were missing for a whole round of tests.
- 📱 LDY-AN00: the property's value and the same workaround. The Android version wasn't noted.

**Also searched as:** logcat empty · no logs · missing logs · Log.d · Log.i · LOGLIMIT · MagicPad 4
