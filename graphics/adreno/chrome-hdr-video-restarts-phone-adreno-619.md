---
devices: [CPH2343]
component: Mesa Turnip's compressed images (UBWC) on Adreno 619
status: workaround-tested
---

# The whole phone restarts while Chrome for Linux plays a 10-bit or HDR video on Adreno 619

📱 OPPO CPH2343 · Android 13 (ColorOS 13) · Snapdragon 695 · Adreno 619, Mesa Turnip

- **Symptom:** between seconds and a few minutes into a 10-bit video, such as HDR on YouTube, the phone
  restarts without warning.
- **Cause:** Turnip reuses memory for a compressed image without clearing the old compression flags. On this
  GPU, writing 16-bit video data over some of those leftovers appears to reset the whole chip.
- **Fix:** in Turnip: clear an image's old compression flags before it is used again ([how](#what-to-do)).
  - **Workarounds for users:** play an 8-bit version of the video, or start Chrome with `--disable-gpu --disable-gpu-compositing`.

## What to do

**In Turnip,** set an image's UBWC flags to zero when a barrier or a render pass moves it out of `UNDEFINED`. The
images concerned have compression blocks smaller than 256 bytes, as 16-bit formats do. Skip memory that another
process may hold, since clearing it could destroy its contents. The fix tested here is a port of
[Armada's patch for the Adreno 650](https://github.com/armada-os/armada/pull/1154), turned on for the Adreno 619.

Turning compression off for `VK_FORMAT_R16_SFLOAT` alone also stopped the restarts. It is a smaller change, but covers
only that format.

**As a user,** without changing the driver, either:

- **Avoid 10-bit video.** Right-click the YouTube player, open "Stats for nerds" and look at the codec. A 10-bit AV1 stream
  has `.10` after the level, as in `av01.0.05M.10`; an 8-bit one has `.08`. "BT.709" alone doesn't mean it's safe: a
  10-bit BT.709 clip restarted the phone too. With 8-bit streams, Chrome kept using the GPU and the phone stayed up.
- **Turn off Chrome's GPU use.** Save your work, quit Chrome completely, and start it with:

  ```sh
  google-chrome-stable --disable-gpu --disable-gpu-compositing
  ```

  Check in `chrome://gpu` that compositing is listed as software. Other programs can still use the GPU.

**These didn't help:** turning off hardware video decoding, GPU rasterization or zero-copy in Chrome;
`TU_DEBUG` set to `sysmem`, `syncdraw`, `flushall` or `nolrz`; `ZINK_DEBUG=norp`; hiding `GL_EXT_texture_norm16`.

## How to check

Android records only "reboot", as after an ordinary restart. Compare the same video with and without Chrome's GPU use.

To get the kernel's log from before the restart without root on ColorOS, dial `*#800#`, start a log capture,
reproduce the fault, then stop and save it. With this fault the log ends in ordinary lines, with no panic and no GPU
fault, and the power chip records a hard reset.

## Details

**How it was traced.** Each run played a 10-bit, 60 fps AV1 clip in Chrome for about a minute while scrolling. HDR, YouTube
and a change of stream weren't needed.

| Change | Result |
|---|---|
| None, 10-bit HDR or 10-bit BT.709 | Restarted, after 5–14 s |
| The same picture size and rate in 8 bits | No restart in 3 runs |
| Nothing drawn, only the video's data uploaded to the GPU | Restarted |
| The same, without the 16-bit uploads | No restart in 1 run |
| Compression off for `r16_float` only | No restart in 3 runs |
| Compression on, old flags cleared | No restart in 3 runs |
| Old flags read and logged, but not cleared | Restarted |

The last two rows show that clearing the flags made the difference, not the extra waiting that came with it.

**The finished patch.** Two one-minute runs and one of four minutes with YouTube's HDR video passed. The same driver with the
patch switched off restarted the phone after about 10 seconds. About a third of the HDR video's frames are still dropped,
as before.

**What isn't proven.** Before clearing, the flags did hold values that Armada reports as resetting the Adreno 650. Nobody
wrote them on purpose here to see the Adreno 619 reset. Why the hardware does this isn't known.

## Tested on

- One CPH2343, on 14 and 22 December 2026, with Chrome 159 and Turnip from Mesa 26.0.8, 26.2.4 and a 27.0 development
  version. All of them restarted the phone without the patch.
- The Adreno 615, 616 and 618 use the same Turnip settings but weren't tested.

## References

- Mesa: [merge request 19316](https://gitlab.freedesktop.org/mesa/mesa/-/merge_requests/19316), open since October 2022, clears
  the flags at the same point for the Adreno 650, where leftover flags restarted the whole machine.
- Armada: [pull request 1154](https://github.com/armada-os/armada/pull/1154), December 2026, reports resets from the same flags in games on
  the Adreno 650.

**Patches from xp:** [tu-zero-ubwc-flags-when-an-image-leaves-undefined](<../../patches/mesa/tu-zero-ubwc-flags-when-an-image-leaves-undefined.patch>)

**Also searched as:** stale compression flags · `R16_SFLOAT` · phone reboots · HDR10 · `PS_HOLD` · `VK_ERROR_DEVICE_LOST` · KGSL
