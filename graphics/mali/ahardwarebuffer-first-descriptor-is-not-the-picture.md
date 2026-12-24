---
devices: [PKM110]
component: MediaTek's graphics allocator (gralloc), native handle of an AHardwareBuffer
status: workaround-tested
---

# Importing an AHardwareBuffer's first file descriptor fails on a MediaTek phone

📱 OPPO PKM110 · Android 16 · Dimensity 8350 · Mali-G615 MC6, Arm driver r44p1

- **Symptom:** code that takes the first file descriptor of an `AHardwareBuffer` as its memory works on Qualcomm and fails here. In
  xp every video surface failed with "Cannot allocate memory".
- **Cause:** the first descriptor is the allocator's own bookkeeping, `gralloc_extra`. The pixels are in the second one.
- **Fix:** in the app: choose the first descriptor that is large enough to hold the picture.

## What to do

```c
/* off_t, not size_t: a failed lseek returns -1, which must not count as large */
off_t need = (off_t)stride * bytes_per_pixel * height;
for (int i = 0; i < handle->numFds; i++) {
    off_t size = lseek(handle->data[i], 0, SEEK_END);
    lseek(handle->data[i], 0, SEEK_SET);
    if (size >= need)
        return handle->data[i];
}
return -1;
```

## How to check

List the links in `/proc/self/fd` for the descriptors of the native handle:

| Phone | Descriptors, in order |
|---|---|
| PKM110 (MediaTek) | `anon_inode:gralloc_extra`, **`/dmabuf`**, `/memfd:gralloc_shared_memory` |
| CPH2343 (Qualcomm) | **`/dmabuf`**, `/dmabuf` |

The size of `gralloc_extra` can't be read, so the loop skips it.

## Details

The picture may also be [compressed](ahardwarebuffer-afbc-read-as-linear.md), so finding the right descriptor isn't always enough.

## Tested on

- xp on 1 October 2026. With the right descriptor, 60 frames each of H.264, HEVC, VP9 and AV1 at 1080p came out exact.
- The same loop found the camera's pixels on the PKM110, TB336FU and CPH2343.
- `AHardwareBuffer_getNativeHandle` isn't part of the public NDK: xp looks it up with `dlsym`.

**Also searched as:** dma-buf
