---
component: Chrome's camera preview on Linux
status: observed
---

# Text reads backwards in Chrome's camera preview, even with the rear camera

Any device · Chrome for Linux 156

- **Symptom:** the preview of a rear camera is mirrored, so signs and text read backwards.
- **Cause:** Chrome always mirrors its own preview. It also doesn't tell sites which way a Linux camera faces, so sites
  mirror it like a front camera.
- **Fix:** none known. Only your own preview is mirrored: others in the call see the picture the right way round.

![One scene twice. In your preview an exit sign and its arrow read backwards. Others see it the right way round.](assets/chrome-rear-camera-mirror.svg)

*Illustration. The scene is invented.*

## What to do

Don't flip the picture in the camera or its driver. The preview would look right, but callers and recordings would get a
mirrored picture.

## How to check

Record a few seconds, or ask someone in the call to read a sign. If they can read it, only your preview is mirrored.

## Tested on

- The mirroring is fixed in [Chrome 156's preview code](https://github.com/chromium/chromium/blob/156.0.8078.47/chrome/browser/ui/views/media_preview/camera_preview/video_stream_view.cc#L119-L132).
  Seen in Chrome and Discord on Android tablets and phones that run Linux programs; the models were not recorded.

**Also searched as:** mirrored webcam · backwards text · facingMode · back camera · selfie
