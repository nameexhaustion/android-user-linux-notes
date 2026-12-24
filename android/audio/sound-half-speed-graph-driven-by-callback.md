---
devices: [PKM110]
component: Audio engines that run their processing from AAudio's data callback
status: workaround-tested
---

# Sound plays at half speed when AAudio's callback drives the audio engine

📱 OPPO PKM110 · Android 16 (ColorOS 16) · Dimensity 8350

- **Symptom:** 6 seconds of sound take 12 seconds to play, with gaps.
- **Cause:** each callback asked for 1,026 frames, and the app woke its engine to fill that. The engine ran several
  blocks right after each other. Programs that keep only 20 ms of sound ready couldn't deliver so fast.
- **Fix:** in the app: run the engine at even intervals from its own timer. Let the callback only copy from a buffer.

## What to do

1. Start one block for each block's length of time, for example with a `timerfd`.
2. Keep the timer in step with the sound hardware: measure how full the buffer is, and lengthen or shorten the interval
   a little. PipeWire has `spa_dll` for this. Its ALSA output works the same way.
3. In the callback, only copy. Don't wait, lock or allocate memory.
4. If the app was frozen for more than about 100 ms, start again from now. Don't run the missed blocks one after
   another.

## Tested on

- xp's PipeWire output on the PKM110, 30 September 2026, with a PulseAudio client that wrote 20 ms at a time. With the
  timer, 22 s of sound took 22.25 s, without gaps.
- A 10-minute run on a Lenovo TB710FU with the timer had no gaps either.
- A game or player that makes its own sound in the callback isn't affected: this is about engines that wait for other
  programs.

**Also searched as:** `AAudioStream_dataCallback` · PipeWire driver node · underrun · burst · quantum
