---
component: AImageReader_acquireLatestImageAsync in the NDK
status: observed
---

# An app aborts in fdsan after AImageReader_acquireLatestImageAsync returned a fence

▤ Lenovo tablet, model not recorded · Android 16

- **Symptom:** a camera, video or screen-capture app aborts now and then with an `fdsan` message about closing a file
  descriptor that something else owns. The stack trace often points to unrelated code.
- **Cause:** when `AImageReader_acquireLatestImageAsync` skips an older image, it hands you a fence that it has
  just given to the skipped image too. Android closes that descriptor later, and so do you.
- **Fix:** in the app: don't call the "latest" function. Take images one by one with
  `AImageReader_acquireNextImageAsync`.

## What to do

1. Call `AImageReader_acquireNextImageAsync` until it reports that there are no more images.
2. Each time you get a newer image, give the older one back with `AImage_deleteAsync`, and pass the older image's own
   acquire fence as its release fence. Then you neither wait for it nor close it.
3. Keep the last image and its fence.

**To find stray closes elsewhere,** tag the descriptors you own with `android_fdsan_exchange_owner_tag`. The app then
aborts where the wrong close happens, not later in innocent code.

Before you take over a fence from a platform call, `fcntl(fd, F_GETFD)` tells whether it is still open, and
`android_fdsan_get_owner_tag(fd)` whether somebody already owns it. If so, `dup` it.

## How to check

The tombstone names the descriptor's number and its expected owner. Log the fence numbers that the reader returns.
With this fault, a number is used again for another file while you still hold it as a fence.

## Tested on

- xp's screen capture, 15 October 2026: one abort, traced to a fence number that had already been closed and used
  again.
- The faulty return was found by reading Android 16's code. That the change ended the aborts isn't recorded.
- [Android's main branch](https://android.googlesource.com/platform/frameworks/av/+/refs/heads/main/media/ndk/NdkImageReader.cpp) still did
  this on 23 December 2026.

**Also searched as:** attempted to close file descriptor
