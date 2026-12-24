---
devices: [TB710FU]
component: Capture buffers imported by Chrome on Qualcomm's driver
status: workaround-tested
---

# Chrome's screen-share picker keeps flashing back over the page after it closes

▤ Lenovo TB710FU · Android 16 · Snapdragon 8 Gen 3 · Adreno 750

- **Symptom:** once a screen share starts, Chrome's window flickers between the live page and old
  content: the closed share picker, or its dimmed background.
- **Cause:** the memory behind each captured frame was freed while Chrome still used it, so every
  import failed. How a failed import brings back an old window picture inside Chrome was not traced.
- **Fix:** in the code that maps dma-bufs to `AHardwareBuffer`s: keep the Android buffer alive for
  as long as any process holds the dma-buf. The flicker stopped in the same test.

![Numbered frames of a page during a share. Before the fix, the closed picker returns in frame 2 and its dimmed background in frame 4. After the fix, every frame shows the live page.](assets/chrome-picker-reversals.svg)

*Illustration. The page and the order of the frames are invented.*

## What to do

Chrome can free its buffer object in one process while its GPU process goes on importing the same
dma-buf. If your code maps dma-bufs to `AHardwareBuffer`s, don't drop the mapping when the client frees
the object. Drop it once nobody else holds the file. The `count:` line in `/proc/self/fdinfo/<fd>`,
less your own references, tells you.

## How to check

Record the window with `screenrecord` during a share. Look for areas whose brightness jumps and comes
straight back within 0.3 s, and look for failed imports (`VK_ERROR_INVALID_EXTERNAL_HANDLE`) in the
log. Android's own consent dialog fading in can look like one such jump.

If a share freezes on one picture instead, see
[the capture reader limit](../../android/video/screen-share-freezes-imagereader-limit.md).

## Details

| 40-second share on the TB710FU | Failed imports | Frames that jumped back |
|---|---:|---:|
| Qualcomm's driver, before the fix | about 3,400 | 1,163 of 1,756 |
| The same, with Chrome redrawing the whole window each time | 3,424 | 455 of 1,319 |
| Turnip, before the fix | 0 | 0 of 1,491, but the shared video stayed black |
| Qualcomm's driver, after the fix, first run | 0 | 0 of 1,885 |
| Qualcomm's driver, after the fix, second run | 0 | 1 of 1,315, the consent dialog fading in |

A steady page therefore does not prove that sharing works: Turnip had no flicker and no video.
Releasing buffers later, and redrawing the whole window, did not cure the flicker.

## Tested on

- Chrome for Linux in xp, whose display server held the buffers.
- The same kind of early release turned [videos green in Firefox](../video-codecs/firefox-video-green-hardware-decoder-sessions.md).

**Also searched as:** getDisplayMedia · stale frame · AHardwareBuffer
