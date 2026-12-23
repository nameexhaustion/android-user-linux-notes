[Field guide](../../README.md) / [Android](../README.md)

# Audio: calls, microphones and headsets

Sound faults that come from how Android and its apps choose microphones, speakers and call modes.

| Symptom | Devices | Fix |
|---|---|---|
| [Music drops to call quality when an app uses a Bluetooth headset's microphone](bluetooth-headset-microphone-moves-music-to-call-quality.md) | YLE-W09 | In the call app: record from the built-in microphone by default. **Workarounds for users:** choose the tablet's own microphone |
| [Others hear a strong echo in calls](echo-in-calls-wrong-microphone-preset.md) | Not recorded | In the app: record with `VOICE_COMMUNICATION`. **Workarounds for users:** wear headphones |
| [The microphone records silence without an error](microphone-records-silence.md) | YLE-W09, PKM110 | In the app: ask Android whether the recording is silenced. **Workarounds for users:** find the reason in the page's table |
| [Videos go silent when you join a call with a monitor connected](video-silent-during-call-with-monitor.md) | Not recorded | In the call app: choose HDMI last. **Workarounds for users:** use a headset, or unplug the monitor for the call |
| [Sound drops out only on Bluetooth headphones](bluetooth-sound-drops-large-aaudio-callbacks.md) | YLE-W09 | In the app: size the buffer from the callbacks you get |
| [The microphone has short gaps in calls on a MediaTek tablet](microphone-gaps-callbacks-in-pairs.md) | TB336FU | In the app: size the buffer by the longest wait between callbacks |
| [Sound plays at half speed when AAudio's callback drives the audio engine](sound-half-speed-graph-driven-by-callback.md) | PKM110 | In the app: run the engine from its own timer |
| [The volume keys don't change the call, or call mode ends by itself](volume-keys-change-media-in-call.md) | YLE-W09 | In the app: play the call as `VOICE_COMMUNICATION` and keep it running |

Crackling sound in Linux programs is under [Linux](../../linux/system/pipewire-audio-crackles-when-system-is-busy.md).
