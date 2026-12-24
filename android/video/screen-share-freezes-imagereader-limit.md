---
devices: [TB710FU]
component: Android AImageReader in a screen-capture app
status: workaround-tested
---

# A screen share freezes for good with AMEDIA_IMGREADER_MAX_IMAGES_ACQUIRED (-30002)

▤ Lenovo TB710FU · Android 16

- **Symptom:** a Discord screen share from Chrome freezes on one picture after seconds to minutes, and
  never recovers.
- **Cause:** the capture code took every image as it arrived and queued it while the encoder was busy.
  At the reader's limit on acquired images, `AImageReader` returned -30002 and stopped calling back.
- **Fix:** in the capture app: let the callback only signal that an image is ready. Let the worker acquire the
  newest image when it has room for one.

![Numbered frames of a share that shows a balloon sinking at sunset. In the first row the picture stops changing after frame 2, in the second the sun and the balloon go on sinking until the moon is out.](assets/discord-share-freeze.svg)

*Illustration. The scene and the moment of the freeze are invented.*

## What to do

- **Prevent it:** never hold more than one waiting image, and release each one before taking another.
- **Recover a stuck reader:** create a new `AImageReader` for the capture. Detaching the display's
  surface and attaching it again never revived the old one. Keep the old reader until the new one has
  sent an image.

**A share can also go silent without -30002.** After a floating window was resized on Android 16, the
callbacks stopped and no error came. The device wasn't recorded, and the remedies below are built but not
confirmed against this case:

- Detach the display's surface with `VirtualDisplay.setSurface(null)` before `resize()`, and attach it afterwards.
- After about two seconds of silence, detach and attach it again. If that brings nothing, create a new reader.
  Wait twice as long before each further attempt, because a still screen is silent too.

## How to check

Count the images your code holds, and log the reader's last error. If the callbacks end right after
-30002 (`AMEDIA_IMGREADER_MAX_IMAGES_ACQUIRED`), this is the fault. A still screen also sends no
images, so silence alone proves nothing.

## Details

Android's documentation says that the reader returns this error
[until images are released](https://developer.android.com/ndk/reference/group/media). Here it did not
start calling again.

The freeze came more often with a game running beside the share. After the change, a follow-up share ran
for 2.5 minutes without a stall.

## Tested on

- Discord in Chrome for Linux on the TB710FU, captured by xp.

**Also searched as:** ImageReader · maxImages · frozen screen share
