---
component: Parsec 150-105c for Linux with FFmpeg 8
status: observed
---

# Parsec for Linux disconnects at once with `decode_frame[341] = -17` on FFmpeg 8

Linux with FFmpeg 8 · seen on Ubuntu 26.04

- **Symptom:** every connection ends right after it starts (status -3). `~/.parsec/log.txt` shows
  `decode_frame[341] = -17`, meaning no decoder.
- **Cause:** Parsec insists on a function, `avcodec_close`, that FFmpeg 8 removed. It rejects the whole library
  when the function is missing.
- **Fix:** in Parsec: stop requiring `avcodec_close`. This follows from the cause and wasn't tried.
  - **Workarounds for users:** add a small substitute library with the missing function. This is the likely way around it, not confirmed with
    Parsec itself.

## What to do

**In Parsec,** treat `avcodec_close` as optional. Parsec already frees the decoder with a separate call, which
does the closing in FFmpeg 8.

**As a user,** you need a substitute library, since FFmpeg 8's `libavcodec.so.62` is the only version in Ubuntu
26.04. The substitute:

- is also named `libavcodec.so.62`, and names the real one by its full path as a dependency, so that everything
  else still comes from FFmpeg;
- adds an `avcodec_close` that does nothing and returns 0.

Put it in a folder of its own and set `LD_LIBRARY_PATH` to that folder for Parsec only.

## How to check

`nm -D <path to libavcodec.so.62> | grep avcodec_close` prints nothing on FFmpeg 8. While Parsec runs,
`grep avcodec /proc/<pid>/maps` is empty too, because it gave the library up.

## Tested on

- Parsec 150-105c, x86, under the FEX emulator in xp. The missing function was found by disassembling Parsec's
  library. x86 FFmpeg could decode H.264 in the same setup.
- With the substitute, a test program found the function. The record doesn't say whether Parsec then connected.
- An ordinary x86-64 PC was not tested. Nothing in the cause depends on FEX or Android.
