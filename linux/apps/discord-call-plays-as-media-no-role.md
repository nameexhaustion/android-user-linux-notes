---
devices: [YLE-W09]
component: Discord's PulseAudio streams, and programs that sort sound into calls and media
status: observed
---

# A Discord call has no call volume, because its sound isn't marked as a call

▤ Honor YLE-W09 · Android 17 (MagicOS 11), Discord for Linux (x86) under the FEX emulator

- **Symptom:** a voice call in Discord for Linux follows the media volume, and Android doesn't switch to call mode. Other
  people's voices were also reported to go back into the call.
- **Cause:** Discord's streams carry no `media.role`, so whatever passes the sound on can't tell a call from music.
- **Fix:** in the audio bridge: treat a playback stream named `playStream` from the application `WEBRTC VoiceEngine` as
  a call. Built in xp, but not tried in a live call.
  - **Workarounds for users:** wear headphones, which keep the others' voices out of the microphone (not tested).

## What to do

A sound server or bridge can recognise a call in this order:

1. The role `Communication` in `media.role` (PulseAudio's `phone`), if the program sets it.
2. The names above, which Discord's stream had.
3. For browsers, a very short requested period while the same program records. Chrome and Firefox set no role either:

   | Playback | Asks for |
   |---|---|
   | Chrome, a page in a call | 5.3 ms |
   | Chrome, a video alone | 10.7 ms |
   | Firefox, a call | 6.25 ms |
   | Firefox, a video | 25 ms |

Don't take every program that plays and records for a call. Software for music does both.

On Android, a call then needs [the right usage and mode](../../android/audio/volume-keys-change-media-in-call.md).

## How to check

`pactl list sink-inputs` shows `application.name`, `media.name` and `media.role` for each stream.

## Tested on

- One Discord call on the YLE-W09, 21 December 2026, looked at twice while it ran. Playback was `USAGE_MEDIA` and the
  mode `MODE_NORMAL`. The microphone did use the call preset.
- The new rule passed a test of the sorting code alone. Call volume and echo haven't been checked with it. How much the
  wrong mode added to the echo isn't known.
- The browsers' numbers are from October 2026, on the same tablet.

**Also searched as:** recStream · PulseAudio phone role
