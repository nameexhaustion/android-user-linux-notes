---
devices: [YLE-W09]
component: Android Bluetooth audio routing
status: observed
---

# Music drops to call quality when an app uses a Bluetooth headset's microphone

▤ Honor YLE-W09 · Android 16 (MagicOS 10)

- **Symptom:** when a call starts in one app, music from another app also changes to the headset's
  low-quality call sound.
- **Cause:** a headset's microphone works only over its call link (HFP). While an app holds the headset
  for a call, Android suspends stereo playback (A2DP) and sends media over the call link too.
- **Fix:** in the call app: record from the built-in microphone unless the user picks the headset.
  - **Workarounds for users:** choose the tablet's own microphone in the call app. The headset then stays in stereo.

## What to do

If you write the app: record from the built-in microphone unless the user picks the headset. When you do
use the headset, release it when the call ends (`clearCommunicationDevice` and `MODE_NORMAL`).

## How to check

Run `adb shell dumpsys audio` during the call. The mode is `MODE_IN_COMMUNICATION`, and the media stream
is routed to the headset's call (SCO) device. The volume keys change only the call's level.

## Tested on

- TOZO NC3 earbuds, with a call test page (a WebRTC loopback) in Chrome for Linux and separate PipeWire
  audio playing beside it. xp, the app that ran them, chose the headset the way a native call app does.
- Stereo returned three to four seconds after the last call stream ended.
- No other headset was tried.

## References

- AOSP: [Engine.cpp](https://android.googlesource.com/platform/frameworks/av/+/refs/heads/main/services/audiopolicy/enginedefault/src/Engine.cpp), the default audio policy, routes media like the call while a call is active.
  Device makers can use their own policy.

**Also searched as:** hands-free · setCommunicationDevice · mono music
