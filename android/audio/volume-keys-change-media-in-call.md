---
devices: [YLE-W09]
component: Android's call mode and call volume for ordinary apps
status: workaround-tested
---

# The volume keys don't change the call, or Android leaves call mode by itself

▤ Honor YLE-W09 · Android 16 (MagicOS 10)

- **Symptom:** during a call in an app, the volume keys change the media volume and the call stays as loud as it was. Or
  `MODE_IN_COMMUNICATION` goes back to `MODE_NORMAL` although the app never asked for that.
- **Cause:** the keys act on the call volume only in call mode, or while something plays as `VOICE_COMMUNICATION`. And
  Android ends an ordinary app's call mode when the app has no call audio running.
- **Fix:** in the app: play the call with `USAGE_VOICE_COMMUNICATION`, and keep that stream or the call's microphone
  running as long as the call lasts.

## What to do

1. Open the call's output with `USAGE_VOICE_COMMUNICATION` and the content type `SPEECH`. Only such sound follows the
   call volume.
2. Open the microphone with [the `VOICE_COMMUNICATION` preset](echo-in-calls-wrong-microphone-preset.md).
3. Then set `MODE_IN_COMMUNICATION`, and start one of the two within 6 seconds.
4. If both sides can be silent, keep playing silence instead of closing the stream.
5. Play everything else as `MEDIA`. It then keeps its own volume.

## Details

**The 6 seconds were read in Android's source, not observed.** `AudioService` checks an app 6,000 ms after it sets the
mode. When the last call stream stops later, it waits as long again before it ends the mode. What counts is playback as
`VOICE_COMMUNICATION` (or its signalling variant) and recording with the `VOICE_COMMUNICATION` preset that isn't
silenced. Music in the same app doesn't count. Apps with the system's permission to change the phone state are exempt.

## How to check

`adb shell dumpsys audio` shows the current mode, who asked for it, and the usage of each playing stream.

## Tested on

- The two volumes, on the YLE-W09, 21 October 2026: the keys changed the call from 1 to 2 and back, and media stayed the
  same.
- The source was read for Android 16, and again on AOSP's main branch on 23 December 2026.

## References

- Android:
  [`AudioService.java`](https://android.googlesource.com/platform/frameworks/base/+/refs/heads/main/services/core/java/com/android/server/audio/AudioService.java),
  `getActiveStreamType`, `updateAudioModeHandlers`

**Also searched as:** `STREAM_VOICE_CALL` · AudioManager.setMode · `CHECK_MODE_FOR_UID_PERIOD_MS` · VoIP
