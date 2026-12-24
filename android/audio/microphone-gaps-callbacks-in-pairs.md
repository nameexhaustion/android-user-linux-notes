---
devices: [TB336FU]
component: AAudio microphone callbacks with the VOICE_COMMUNICATION preset
status: workaround-tested
---

# The microphone has short gaps in calls, because its callbacks come in pairs

▤ Lenovo TB336FU · Android 15 (ZUI 17) · MediaTek MT6835

- **Symptom:** a recording made for a call has short gaps, about 6% of the blocks. The CPU is half idle, and Android
  reports no lost audio.
- **Cause:** 960 frames (20 ms) should arrive every 20 ms. On this tablet they often come as two callbacks at once,
  after 36 to 42 ms. A buffer that covers only one callback is empty by then.
- **Fix:** in the app: size the buffer by the longest wait between callbacks, not by the size of one callback.

## What to do

1. In the callback, measure the time since the last one and keep the longest.
2. Hold back that much sound, plus a margin, before you pass it on.
3. Let the value fall again slowly, so that one long pause doesn't add delay for good. xp keeps it for 10 s and then
   lowers it by 0.5% of each block's length.

The price is delay: about 24 ms more here. Where callbacks are even, it adds almost nothing.

## Details

| At 48 kHz, blocks of 1,024 frames | Before | After |
|---|---|---|
| Held back | About 2,500 frames | About 3,650 frames |
| Gaps in 10 s | 10–24 | 2 in the first 10 s, then none for 65 s |

The longest waits were 1,930 to 2,150 frames.

## Tested on

- Calls in Chrome for Linux through xp's microphone, 29 October 2026. Other presets and other MediaTek devices weren't
  compared.

**Also searched as:** `AAUDIO_INPUT_PRESET_VOICE_COMMUNICATION` · `AAudioStream_dataCallback` · underrun · microphone dropouts · jitter
