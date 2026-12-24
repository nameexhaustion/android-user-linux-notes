---
devices: [YLE-W09]
component: Android's sensitive content protection for screen sharing
status: observed
---

# Screen share turns black with "App content hidden from screen share for security"

▤ Honor YLE-W09 · Android 16 (MagicOS 10)

- **Symptom:** during a screen share, one app's windows turn black for the viewers, often right after the
  screen rotates. Android shows "App content hidden from screen share for security".
- **Cause:** the app has a notification that Android takes for a one-time code. Ordinary names such as
  `user1` or `xp-x86` can match. All of the app's windows then stay hidden until the share ends.
- **Fix:** in the app with the notification: keep words that look like codes out of notifications that stay up.
  - **Workarounds for users:** dismiss the notification and start the share again.

![A shared screen as a viewer sees it. One app's window is solid black while the window beside it is normal. On the right, both are visible.](assets/share-one-app-black.svg)

*Illustration. The apps and their contents are invented.*

## What to do

**If you write the app:** a word of five to eight letters and digits with at least one digit, or four
digits, can match at the start of the text, or when it follows a space, bracket, quote, colon or a Chinese or
Japanese character. Two groups of three digits, such as `123 456`, match too. Reword the text if you can. If the
name has to stay, put an invisible character in front of each word: a zero-width space (U+200B) after a
space, hyphen or slash, and a word joiner (U+2060) elsewhere. Never do this to text that may hold a real
code.

**If you share your screen:** the developer option "Disable screen share protections" turns the
protection off for every app. Real codes would then be visible to viewers, so turn it back on afterwards.

## How to check

While the share is black:

- `adb shell dumpsys notification --noredact` shows `mSensitiveContent=true` on the notification at fault.
- `adb shell dumpsys window` lists the app with `windowToken=null` among the blocked windows.

Both dumps contain private text, so don't post them whole.

## Details

Android 15 added this protection. While a screen is being captured, a notification assistant checks
notifications for codes, first with a pattern and then by language and context. That is why only some
posts of the same notification are flagged. Android adds blocked apps during a share and doesn't remove
them before it ends. The message appears when a blocked window is shown again, which a rotation does to
all of them.

Which apps are checked depends on the version:

| System | Apps checked |
|---|---|
| Android 15 | every app |
| Android 16 | only the default SMS app |
| YLE-W09, Android 16 (MagicOS 10) | every app, through Honor's copy of an older check |

## Tested on

- Chrome for Linux sharing from xp, whose own status notification listed names like the ones above.
- The invisible characters were checked against Android's and Honor's patterns with three million
  generated strings, and none matched. A repeated share on the tablet isn't recorded.
- The rows for Android 15 and 16 come from Android's source.

## References

- Android: [screen share protection](https://developer.android.com/about/versions/15/behavior-changes-all#screenshare-protection) in Android 15
- AOSP: [SensitiveContentProtectionManagerService](https://android.googlesource.com/platform/frameworks/base/+/refs/heads/android16-release/services/core/java/com/android/server/SensitiveContentProtectionManagerService.java)

**Also searched as:** OTP · MediaProjection
