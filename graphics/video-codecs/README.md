[Field guide](../../README.md) / [Graphics](../README.md)

# Video codecs: faults of hardware decoders and encoders

What MediaTek's, Qualcomm's and Samsung's video hardware gets wrong or refuses. A *VA-API driver* here is a layer that lets Linux
programs use Android's video hardware.

| Symptom | Devices | Fix |
|---|---|---|
| [Screen mirroring stays black, the HEVC encoder says `NO_MEMORY`](hevc-encoder-no-memory-at-high-refresh-rate.md) | SM-X610, TB336FU | In the app: check size and frame rate together. **Workarounds for users:** choose a smaller size or a lower frame rate |
| [Black blocks over a remote desktop in Firefox](firefox-black-blocks-qualcomm-av1-minimum-size.md) | YLE-W09, TB710FU | In the video driver or web app: decode regions below the decoder's minimum in software |
| [H.264 video is black in Chrome on a MediaTek device](chrome-black-video-mediatek-h264-overlay.md) | TB336FU | In the video driver: leave out overlay output |
| [Some videos on a page turn green in Firefox](firefox-video-green-hardware-decoder-sessions.md) | YLE-W09, TB710FU | In the video driver: three separate fixes. **Workarounds for users:** set `media.hardware-video-decoding.enabled` to `false` |
| [Shared text stays blurry after a window closes or a page scrolls](mediatek-hevc-blur.md) | TB336FU | In the sending app: request a key frame during the change |
| [Large HEVC key frames and bursts when scrolling starts, even at a low bitrate](qualcomm-hevc-large-key-frames-and-scroll-bursts.md) | TB522FU | In the sending app, allow for bursts when sizing the stream |
| [Text still loses detail after the app asks the HEVC encoder to reset the minimum QP](qualcomm-hevc-text-detail-after-qp-reset.md) | TB522FU | In the sending app, leave both minima unset from the start |
| [Qualcomm's HEVC encoder accepts a long-term reference request but leaves it out at variable bitrate](qualcomm-hevc-no-long-term-reference-vbr.md) | TB522FU | None known at variable bitrate. For a fresh picture, request a key frame |
| [Chrome flashes between old and new scenes after seeking](chrome-old-frames-after-seeking-mediatek.md) | LDY-AN00 | In the video driver: hold back work while pictures are still being decoded |
| [Chrome for Linux doesn't use the hardware H.264 encoder on a MediaTek phone](chrome-software-encoding-mediatek-h264-vbr-only.md) | PKM110 | In the VA-API driver: offer CBR |
| [MediaTek's encoder drops to 6 frames per second when `operating-rate` is set](mediatek-encoder-stalls-operating-rate.md) | PKM110 | In the app: leave the key out |
| [MediaTek's encoder never sends the codec configuration](mediatek-encoder-no-codec-config-prepend.md) | PKM110 | In the app: don't set `prepend-sps-pps-to-idr-frames`; add the headers yourself |
| [Qualcomm's H.264 encoder stalls after about 175 frames](qualcomm-h264-encoder-stalls-timestamps-too-close.md) | TB710FU | In the app: don't put timestamps closer together than frames arrive |
| [AV1 hardware decoding in FFmpeg is slower than software on a MediaTek phone](mediatek-av1-slow-one-frame-at-a-time.md) | PKM110 | In the player: send frames ahead, or set `operating-rate` to 120 |
| [Qualcomm's decoder holds frames back when a program needs each one at once](qualcomm-decoder-holds-frames-decode-order.md) | TB710FU | In the program: ask for decode order with two MediaCodec keys |
| [FFmpeg's `h264_v4l2m2m` encoder loses the last frames](ffmpeg-v4l2m2m-encoder-loses-last-frames.md) | PKM110 | In the V4L2 driver: at least 16 CAPTURE buffers. **Workarounds for users:** try `-num_capture_buffers 16` (not tested) |
| [A 4K decoder fails to start with -10000, though the phone's codec file lists 4K](decoder-size-limit-lower-than-vendor-xml.md) | CPH2343 | In the app: ask `MediaCodecInfo` for the limits. **Workarounds for users:** choose 1080p or less |
| [MediaTek's VP9 decoder fails before the first picture of a stream with spatial layers](mediatek-vp9-spatial-layers-decoder-error.md) | TB336FU | None known. In the app: decode in software when it fails (not tried) |
| [A V4L2 client misses the last frames of a VP9 clip](v4l2-vp9-missing-last-frames.md) | CPH2343 | In the client, keep handling resolution changes while draining the decoder |
| [An AV1 screen share in a call is black, other AV1 video plays](av1-screen-share-black-no-order-hints.md) | YLE-W09 | In the VA-API driver: write `use_ref_frame_mvs` only with order hints. **Workarounds for users:** turn off hardware video decoding (not tested) |
| [A VA-API driver works in FFmpeg but fails in Chrome](vaapi-driver-works-in-ffmpeg-fails-in-chrome.md) | TB710FU | In the VA-API driver: accept buffers in any order, and don't rely on `vaSyncSurface` |

Colours that go wrong only when the GPU samples the video are under [Mali](../mali/README.md) and [Xclipse](../xclipse/README.md).
Faults in the app around the codec are under [Android video](../../android/video/README.md).
