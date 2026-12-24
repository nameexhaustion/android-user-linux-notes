---
devices: [YLE-W09]
component: AAudio data callbacks on Bluetooth (A2DP) output
status: workaround-tested
---

# Sound drops out only on Bluetooth headphones, because AAudio's callbacks are much larger

▤ Honor YLE-W09 · Android 16 (MagicOS 10) · Snapdragon 8 Gen 5

- **Symptom:** an app's sound loses pieces all the time with Bluetooth headphones, and is fine on the speaker.
- **Cause:** on Bluetooth, Android moved the stream to an output with a large buffer. Its callbacks asked for about
  8,650 frames (180 ms) at a time, too much for the app's fixed buffer.
- **Fix:** in the app: size the buffer from the callbacks you really get, not from the speaker's.

## What to do

- Note the largest `numFrames` that your callback has seen, and check it again after every change of output. A stream
  reopened after a disconnect can have another size.
- Between the thread that makes sound and the callback, leave room for two of the largest callbacks, one block of your
  own and a margin.
- Count what you drop for lack of room and what is missing separately. Here the first count rose all the time, and
  nothing was missing.

`AAudioStream_setFramesPerDataCallback` can fix the size. That wasn't tried.

## Details

The stream had the performance mode `NONE`. Android gave it an `AudioTrack` of 17,298 frames and called for half of that
each time. xp's buffer then needed up to about 23,000 frames and had 16,384. With 32,768 it fits.

On other devices, the speaker's callbacks were between 1,026 and 1,922 frames.

## Tested on

- One pair of Bluetooth headphones (A2DP) on the YLE-W09, 27 October 2026. Other devices weren't tried with Bluetooth
  for this.

## References

- Android: [AAudio](https://developer.android.com/ndk/guides/audio/aaudio/aaudio)

**Also searched as:** `AAudioStream_dataCallback` · deep buffer · ring buffer · Oboe · dropped audio · `AAUDIO_PERFORMANCE_MODE_NONE`
