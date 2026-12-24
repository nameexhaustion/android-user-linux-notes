---
devices: [LDY-AN00]
component: Android MediaCodec client that flushes at startup
status: workaround-tested
---

# HEVC video never shows its first frame when MediaCodec is flushed at startup

📱 Honor LDY-AN00 · Android 17 · MediaTek MT6993

- **Symptom:** now and then a ten-bit HEVC stream starts and no frame ever arrives.
- **Cause:** the stream was flushed before its first frame, and the flush also threw away the codec's
  output format, which was still waiting in a queue. MediaCodec does not announce an unchanged format
  again, so the client waits for it forever.
- **Fix:** in the player: when flushing, discard queued pictures and keep pending format changes, in the
  codec's callback queue and in every queue after it. Tested on the decoder alone, not in a player.

## What to do

Check every queue between `MediaCodec` and your renderer. A flush should drop pictures and let format
changes through. This applies to any client that seeks or flushes right after starting, whatever the
codec.

## How to check

Flush the decoder within the first 50 ms, before any output, and repeat. In the failing runs the flush
came 40 to 50 ms after the start. If the log shows an output format but the client never sets up its
output, this is the fault.

## Details

The failure appeared in 3 of about 200 short decodes, all under load. Restarting the decoder earlier
on purpose raised it to 7 of 30. With format changes kept, all 60 trials of the same kind delivered
frames, through 120 restarts.

Android's documentation describes a related loss: after a flush
[immediately or shortly after start](https://developer.android.com/reference/android/media/MediaCodec),
codec-specific data may be lost and has to be submitted again.

## Tested on

- HEVC Main 10 decoded directly on the LDY-AN00. No fix was verified in a player.

**Also searched as:** MediaCodec.flush · output format changed · no first frame
