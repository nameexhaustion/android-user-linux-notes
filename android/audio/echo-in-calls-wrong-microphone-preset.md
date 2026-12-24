---
component: Android audio input presets
status: observed
---

# Others hear a strong echo in calls because the app records with the generic microphone preset

Android · device model not recorded

- **Symptom:** in a voice call the other side hears themselves, with static on top.
- **Cause:** Android runs its echo canceller and noise suppressor for the `VOICE_COMMUNICATION` input
  preset. An app that records with the generic preset gets the raw microphone, speaker sound included.
- **Fix:** in the app: record calls with `VOICE_COMMUNICATION`. The echo wasn't measured after the change.
  - **Workarounds for users:** wear headphones, which keep the speaker's sound out of the microphone.

## What to do

- In AAudio, call `AAudioStreamBuilder_setInputPreset` with `AAUDIO_INPUT_PRESET_VOICE_COMMUNICATION`.
  With `AudioRecord`, use `MediaRecorder.AudioSource.VOICE_COMMUNICATION`.
- Offer another preset for music. This one shapes the sound for speech, and some devices isolate the
  voice.
- Name the microphone you want when a Bluetooth headset is connected. With this preset Android can pick
  the headset, which then [records silence](microphone-records-silence.md).

## How to check

Run `adb shell dumpsys audio` during the call. The recording should show `src:VOICE_COMMUNICATION`.
Discord's Android app records that way.

## Tested on

- x86 Discord under FEX in xp. The echo was reported with the generic preset, and the preset was
  changed for that reason. No measurement of the echo afterwards is recorded.
- Discord cancels echo itself too, but it ran slowly under FEX. An app that runs at full speed may
  suffer less.

## References

- Android: [VOICE_COMMUNICATION](https://developer.android.com/reference/android/media/MediaRecorder.AudioSource#VOICE_COMMUNICATION)

**Also searched as:** AcousticEchoCanceler
