---
devices: [YLE-W09, PKM110]
component: Android microphone access and routing
status: workaround-tested
---

# The microphone records silence without an error

▤ Honor YLE-W09 · Android 16 (MagicOS 10)<br>
📱 OPPO PKM110 · Android 16 (ColorOS 16)

- **Symptom:** a recording starts normally but contains only zeros.
- **Cause:** Android silences an app's microphone instead of returning an error. The table lists the
  usual reasons.
- **Fix:** in the app: ask Android whether the recording is silenced, and tell the user. To record in the
  background or from a headset, see [What to do](#what-to-do).
  - **Workarounds for users:** find the reason in the table.

| Reason | What the user can do |
|---|---|
| Recording began while the app was in the background | Open the app, then start recording |
| A Bluetooth headset is connected, but the app hasn't claimed it for a call | Choose the device's own microphone, or claim the headset (below) |
| Another app is recording, or a phone call is active | End the other recording or the call |
| The microphone switch in Quick Settings is off | Turn it on |

## What to do

**Detect it.** Register `AudioManager.registerAudioRecordingCallback` and check
`AudioRecordingConfiguration.isClientSilenced()`. AAudio has no callback of its own for this.

**Background.** The app needs a foreground service of type `microphone`. On Android 14 or later that
type can be added only while the app is in front, otherwise `startForeground` throws
`SecurityException`. A recording that began in front continues when the app goes to the background.

**Bluetooth.** A headset's microphone gives silence until the app makes the headset its communication
device with `AudioManager.setCommunicationDevice` and sets `MODE_IN_COMMUNICATION`. Undo both after the
recording. All sound then
[drops to call quality](bluetooth-headset-microphone-moves-music-to-call-quality.md), so use the headset
only if the user asks for it. For the built-in microphone, set its device id on the stream.

## Details

When two apps record, Android gives the microphone to one of them. It prefers a recording marked as
private, such as a call, then the app with a visible window, then the one that started last. Two
recordings within one app both get sound.

Android also ends an ordinary app's call mode if it neither plays nor records for about six seconds.

## Tested on

- PKM110: a recording started in the background was silenced within a second. One that began in front
  went on in the background.
- YLE-W09, with TOZO NC3 earbuds: the headset's microphone worked once it was the communication device.
  Which headset first recorded silence isn't recorded.
- Silence during a phone call, and the order between apps, come from Android 16's source.

## References

- Android: [Sharing audio input](https://developer.android.com/media/platform/sharing-audio-input)

**Also searched as:** `FOREGROUND_SERVICE_MICROPHONE` · silent microphone
