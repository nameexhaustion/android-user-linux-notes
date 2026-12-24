---
devices: [PKM110]
component: Chrome for Linux with hardware video decoding
status: workaround-tested
---

# Chrome uses about 630 MB more graphics memory while a 4K video plays with hardware decoding

📱 OPPO PKM110 · Android 16 (ColorOS 16) · Dimensity 8350 · Mali-G615, driver r44p1

- **Symptom:** opening a page with a 4K video in Chrome for Linux takes several hundred megabytes of
  graphics memory at once.
- **Cause:** mostly the pictures held for decoding. Chrome asks for a fixed set of 4K buffers, and
  Android's decoder keeps a set of its own. It isn't a leak.
- **Fix:** none known.
  - **Workarounds for users:** if memory runs short, start Chrome with `--disable-accelerated-video-decode`. That
    cut the increase to about 70 MB, but the CPU then decodes the video.

## What to do

Quit Chrome fully, then start it with `google-chrome-stable --disable-accelerated-video-decode`. What this
costs in speed and power wasn't measured. With hardware decoding left on, scrolling the video out of view
also released nearly all of the memory.

## How to check

1. Start Chrome with a blank page and note the DMA-BUF memory in `adb shell dumpsys meminfo`.
2. Play the video for a few seconds and note it again.
3. Quit Chrome and repeat both steps with the flag.

Compare the increase of each launch with its own starting value. A leak would keep growing with every
loop. Here the memory stopped growing within four seconds and stayed level for 15 loops.

## Details

The video was H.264 at 3840 × 2160 and 30 frames per second, looping every 3.7 seconds. Chrome's GPU
process held 26 buffers of 4K size, about 303 MB. Most of the rest belonged to Android's decoder. Giving
the app that reads the decoded pictures fewer images (8 or 4 instead of 16) saved nothing.

## Tested on

- 📱 OPPO PKM110, in November 2026, on one web page. Values varied by about 50 MB between runs. The raw
  runs weren't kept.
- Not every extra buffer was traced to the decoder.

**Also searched as:** hardware decode · dmabuf · memory leak
