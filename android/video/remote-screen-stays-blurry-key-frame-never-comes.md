---
devices: [TB336FU]
component: MediaCodec encoders fed from a surface
status: workaround-tested
---

# A mirrored screen stays blurry or broken until something moves

▤ Lenovo TB336FU · Android 15 (ZUI 17) · MediaTek MT6835

- **Symptom:** after a lost packet, a remote view of a still screen keeps a soft or old picture. It repairs itself
  only when something on the screen changes.
- **Cause:** the viewer asks for a key frame, but the encoder produces one only from its *next* input picture. A still
  screen gives it none.
- **Fix:** in the mirroring tool: if no key frame comes within 250 ms, create the virtual display and the encoder
  again.
  - **Workarounds for users:** move something on the mirrored screen.

## What to do

1. Ask for a key frame as usual with `PARAMETER_KEY_REQUEST_SYNC_FRAME`.
2. If none has left the encoder after 250 ms, stop the stream and make a new one. A new virtual display always draws
   the screen once, and that picture becomes a key frame.
3. Set `KEY_REPEAT_PREVIOUS_FRAME_AFTER` so that a picture sharpens after a change. Don't rely on it for repairs,
   because the encoder repeats the last picture only about ten times and then goes silent.

## How to check

Leave the screen still for a few seconds, ask for a key frame, and note when the next frame comes. On this tablet none
came for 7 seconds. With step 2 it came after about 0.9 seconds.

## Tested on

- xp's remote screen helper with a test viewer, 29 October 2026.
- The ten repeats were seen here and are also in Android's source (`GraphicBufferSource`). Encoders that a maker feeds
  in another way may differ.

## See also

[A mirrored screen that runs at 60 Hz](../../hardware/displays/mirrored-screen-stuck-at-60-hz.md)

**Also searched as:** request-sync · repeat-previous-frame-after · scrcpy
