---
devices: [CPH2343]
component: AHardwareBuffer CPU usage flags, Qualcomm's buffer allocator
status: timing-tested
---

# Small CPU updates to an AHardwareBuffer take 3.5 ms instead of 0.2 ms

📱 OPPO CPH2343 · Android 13 (ColorOS 13) · Adreno 619

- **Symptom:** an app changes a few lines of a screen-sized buffer with the CPU, and each update costs 3.5 ms.
- **Cause:** the buffer was allocated with `AHARDWAREBUFFER_USAGE_CPU_WRITE_OFTEN`. The phone's allocator then cleans
  the CPU cache for the *whole* buffer at each unlock.
- **Fix:** in the app: allocate it with `AHARDWAREBUFFER_USAGE_CPU_WRITE_RARELY`.

## What to do

1. Use `CPU_WRITE_RARELY` for buffers that you fill once per frame from top to bottom, however often that is. The name
   is misleading: here it selects memory that needs no cache cleaning.
2. Write whole rows, and don't read the buffer back. Reading such memory is slow.
3. Locking only a rectangle doesn't help. The whole buffer was cleaned all the same.
4. Measure on your own devices. The flag is a hint, and each maker's allocator treats it differently.

## How to check

Time `AHardwareBuffer_lock`, the copy and `AHardwareBuffer_unlock` separately for a small change. With this fault the
unlock takes almost all of it, and the time follows the size of the buffer, not of the change.

## Drawing with `ANativeWindow_lock` instead

It isn't a faster way for small changes. `ANativeWindow_lock` with `ANativeWindow_unlockAndPost` took about 10 ms on the PKM110, even
when only 2,000 pixels changed, and 4 to 9 ms on the CPH2343. At 120 Hz a frame has 8.3 ms. What takes the time wasn't
established. [Layers of your own](anativewindow-lock-slow-use-surface-layers.md) took 0.5 to 0.9 ms.

## Tested on

- xp on the CPH2343, September 2026: 3.5 ms with `OFTEN` and 0.2 ms with `RARELY` for lock, copy and unlock together.
- 📱 OPPO PKM110 (MediaTek): no difference between the two.
- That the time goes into cleaning the cache was concluded from the timings. The allocator's source wasn't read.

**Also searched as:** `AHardwareBuffer_unlock slow` · gralloc · cache flush
