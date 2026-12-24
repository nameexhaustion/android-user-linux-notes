---
devices: [PKM110]
component: Mesa Zink before 26.1 on Arm's Vulkan driver, dma-bufs without a modifier
status: fixed-upstream
fixed_in: "Mesa 26.1.0 for Arm's driver (commit d5ce03fa2119), 26.2.0 for Qualcomm's (0752d8b08d17)"
---

# WebRTC video from a canvas is stuck at 640×360 in Chrome: "driver can't handle INVALID<->LINEAR!"

📱 OPPO PKM110 · Android 16 · Mali-G615 MC6, Arm driver r44p1

- **Symptom:** a WebRTC stream that Chrome captures from a canvas stays at 640 × 360 and about 11 kbit/s, and hardly
  moves. Mesa prints `zink: display server doesn't support DRI3 modifiers and driver can't handle INVALID<->LINEAR!`.
- **Cause:** Chrome passes the frames on as dma-bufs that don't name their layout (no modifier). Zink takes such a buffer
  as linear only for drivers on a list. Arm's driver wasn't on it, so every import failed.
- **Fix:** fixed upstream. Use Mesa 26.1.0 or later with Arm's driver, or 26.2.0 or later with Qualcomm's own.

## What to do

- **On a driver without `VK_KHR_maintenance5`,** such as Arm's r44p1, take 26.1 and not 26.2.
  [Zink doesn't start there with 26.2](zink-26-2-needs-maintenance5.md). It also needs
  [`nullDescriptor`](../mali/zink-software-rendering-no-null-descriptor.md) from a driver layer.
- **To stay on an older Mesa,** apply the upstream commit. It adds the driver to a list in `init_driver_workarounds()`.
- **If you hand out buffers,** in a compositor or a container: name the modifier whenever you know it. A buffer
  without one has to be linear. If it is compressed, the picture will be wrong instead of missing.

## How to check

Start Chrome from a terminal and look for the message. In `chrome://webrtc-internals`, a healthy stream climbs from
640 × 360 to its full size.

## Details

| Mesa 26.0.8 on the PKM110 | Size | Rate | Bit rate |
|---|---|---|---|
| Unchanged, 530 failed imports | 640 × 360 | not recorded | 11 kbit/s |
| Arm's driver added to the list | 1280 × 720 | 26 fps | 834 kbit/s |

Mesa refused these buffers on purpose. The check came in 2023, because some drivers drew a broken picture from them. Arm
and Qualcomm later added their own drivers to the list.

On a Lenovo TB710FU with Qualcomm's driver, the same kind of stream was stuck too, and the change alone didn't cure it.
There, [frames were freed too early](../adreno/chrome-share-picker-keeps-flashing-back.md) and
[the encoder stalled](../video-codecs/qualcomm-h264-encoder-stalls-timestamps-too-close.md).

## Tested on

- Chrome 154 in xp, sending a canvas to itself as H.264, 5 October 2026. Mesa was Ubuntu's 26.0.8, with a patch that makes the
  same change for Arm's driver as the upstream commit.
- The stream wasn't measured again on Mesa 26.1 or later. Which releases have the change was read in the source.

## References

- Mesa: [commit d5ce03fa](https://gitlab.freedesktop.org/mesa/mesa/-/commit/d5ce03fa2119), February 2026, adds Arm's driver
  ([merge request 39736](https://gitlab.freedesktop.org/mesa/mesa/-/merge_requests/39736))
- Mesa: [commit 0752d8b0](https://gitlab.freedesktop.org/mesa/mesa/-/commit/0752d8b08d17), June 2026, adds Qualcomm's
  ([merge request 42116](https://gitlab.freedesktop.org/mesa/mesa/-/merge_requests/42116))
- Mesa: [commit 1c3db3e3](https://gitlab.freedesktop.org/mesa/mesa/-/commit/1c3db3e39a7c), 2023, brought in the refusal

**Also searched as:** `can_do_invalid_linear_modifier` · `DRM_FORMAT_MOD_INVALID` · `DRM_FORMAT_MOD_LINEAR` · captureStream · dma-buf · 640x360
