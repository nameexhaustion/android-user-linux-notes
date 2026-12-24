---
devices: [TB336FU]
component: Chrome for Linux camera ranking
status: workaround-tested
---

# Chrome for Linux opens the front camera although the site asks for the rear one

▤ Lenovo TB336FU · Android 15 (ZUI 17)

- **Symptom:** you choose the rear camera on a site such as Discord, and Chrome keeps showing the front one.
- **Cause:** Chrome keeps its own order of cameras and opens the first that meets the site's *required* conditions.
  Preferences don't count.
- **Fix:** in the web page: request the camera by its exact ID.
  - **Workarounds for users:** put the camera you want first in `chrome://settings/content/camera`, or use the camera icon in
    the address bar.

## What to do

If you write the site, request the camera with an exact ID:

```js
navigator.mediaDevices.getUserMedia({ video: { deviceId: { exact: id } } })
```

An `ideal` or `advanced` ID, a preferred size and `facingMode` all lost to Chrome's order. On Linux, Chrome doesn't know
which way a camera faces.

## How to check

Swap the two cameras in Chrome's settings. If the site now opens the other camera with an unchanged request, this is
the cause.

## Details

Chromium stores the order as
[its video input preference list](https://chromium.googlesource.com/chromium/src/+/d70a7b6e17f54f53032b2928976d59cd3be6fb3a/chrome/browser/media/prefs/capture_device_ranking.cc).
In the profile's `Preferences` file it is `media.video_input.user_preference_ranking`.

## Tested on

- Headless Chrome 156 on the TB336FU, with both orders. Discord showed the same behaviour.

**Also searched as:** deviceId exact · webcam · V4L2
