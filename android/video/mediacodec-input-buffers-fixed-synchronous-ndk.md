---
devices: [PKM110]
component: Android's NDK MediaCodec in synchronous mode
status: observed
---

# MediaCodec keeps too few input buffers when the NDK is used without callbacks

📱 OPPO PKM110 · Android 16 (ColorOS 16) · Dimensity 8350

- **Symptom:** a decoder that asks for more input at once after it has started doesn't get it. Android's log says
  `converted 4 buffers to array mode of 4`.
- **Cause:** without callbacks, `AMediaCodec_getInputBuffer` uses Android's old list of buffers, whose length is fixed
  at the first call. MediaTek's AV1 decoder raises its input delay to 4 only later.
- **Fix:** in the app: set callbacks with `AMediaCodec_setAsyncNotifyCallback` before `configure`. The number of input
  buffers can then grow.

**How much this matters isn't settled.** One of xp's notes blames it for `c2.mtk.av1.decoder` no longer handing out
input buffers. The measurements of the same day say that the stall they looked into had another cause. Both agree on the
limit, and that callbacks remove it.

## What to do

If the rest of your program needs blocking calls, let the callbacks fill two queues, one for input and one for output,
and read from those. xp does this.

In Java, `MediaCodec.getInputBuffer(index)` is a different call from the old `getInputBuffers()`. Whether it is affected
wasn't checked.

## Details

Read in Android's source, not measured: a decoder starts with 4 input buffers plus the delays it reports. When it
reports a larger delay later, `CCodecBufferChannel` raises the number, except for the old list. That one keeps its
length, and the difference is only noted as "extra slots".

## Tested on

- The log line and the later delay were seen on the PKM110 on 30 September 2026. xp has used callbacks since. No run
  compared the two ways with everything else unchanged.
- If AV1 is only slow there, see
  [the page on feeding one frame at a time](../../graphics/video-codecs/mediatek-av1-slow-one-frame-at-a-time.md).

## References

- Android:
  [`NdkMediaCodec.cpp`](https://android.googlesource.com/platform/frameworks/av/+/refs/heads/main/media/ndk/NdkMediaCodec.cpp),
  [`CCodecBufferChannel.cpp`](https://android.googlesource.com/platform/frameworks/av/+/refs/heads/main/media/codec2/sfplugin/CCodecBufferChannel.cpp),
  read on 23 December 2026

**Also searched as:** `AMediaCodec_dequeueInputBuffer`
