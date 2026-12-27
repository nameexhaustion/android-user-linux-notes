[Field guide](../../README.md) / [Android](../README.md)

# Video: decoding, playback, cameras and screen sharing

Faults in how apps use Android's cameras, codecs and image buffers.

## Picture freezes or never appears

| Symptom | Devices | Fix |
|---|---|---|
| [A screen share freezes for good, error -30002](screen-share-freezes-imagereader-limit.md) | TB710FU | In the app: take an image only when there is room for one |
| [The camera picture freezes when a second app opens the camera](camera-stops-when-second-app-opens-it.md) | CPH2343 | In the first app: wait until the camera is free, then reopen it. **Workarounds for users:** close the other app |
| [HEVC video never shows its first frame](hevc-no-first-frame-after-early-flush.md) | LDY-AN00 | In the player: keep pending format changes when flushing the codec |
| [A remote screen lags by seconds on slow Wi-Fi](remote-screen-lags-seconds-on-slow-wifi.md) | PKM110 | In the sending app: a small send buffer, and a bitrate set from the measured delay. **Workarounds for users:** choose a lower bitrate, or use 5 GHz Wi-Fi |
| [Screen mirroring falls 100–240 ms behind while scrolling](screen-mirroring-lags-frames-wait-in-encoder.md) | TB710FU | In the mirroring tool: hold the newest frame while the encoder has three |
| [An app aborts in fdsan after `AImageReader_acquireLatestImageAsync`](fdsan-abort-aimagereader-acquirelatestimageasync.md) | Not recorded | In the app: take images one by one with `acquireNextImageAsync` |
| [A command-line tool using MediaCodec crashes when it exits](app-process-tool-crashes-at-exit-after-mediacodec.md) | PKM110 | In the tool: clean up, then end it with `_exit()` |
| [MediaCodec keeps too few input buffers without callbacks](mediacodec-input-buffers-fixed-synchronous-ndk.md) | PKM110 | In the app: use `AMediaCodec_setAsyncNotifyCallback` |

## Wrong colour, blocks or blur

| Symptom | Devices | Fix |
|---|---|---|
| [A camera preview turns almost white with a brightness effect](camera-preview-white-agsl-brightness-shader.md) | TB522FU | In the app, work on 0–1 or divide before multiplying. **Workarounds for users:** turn the effect off |
| [The camera picture is much darker than in the camera app](camera-picture-dark-fixed-frame-rate-range.md) | Not recorded | In the app: ask for a range such as 15–30 fps. **Workarounds for users:** add light, or choose a lower frame rate |
| [A mirrored screen stays blurry until something moves](remote-screen-stays-blurry-key-frame-never-comes.md) | TB336FU | In the tool: restart the stream if no key frame comes within 250 ms. **Workarounds for users:** move something on the mirrored screen |
| [10-bit video comes out of MediaCodec as 8-bit](ten-bit-video-becomes-eight-bit-p010.md) | TB710FU | In the app: ask for `COLOR_FormatYUVP010` |
| [Video is 1088 lines high instead of 1080](mediacodec-output-size-unknown-before-first-frame.md) | TB710FU, PKM110, CPH2343 | In the wrapper: read the size from the stream's headers |

## High CPU use

| Symptom | Devices | Fix |
|---|---|---|
| [Hardware video decoding still takes most of a CPU core](hardware-decoding-high-cpu-byte-buffers.md) | TB710FU, PKM110, CPH2343 | In the app: let the decoder write to a `Surface` |

Faults of a chip's own decoder or encoder are under [video codecs](../../graphics/video-codecs/README.md), and wrong colours from
a GPU driver under [Adreno](../../graphics/adreno/README.md), [Mali](../../graphics/mali/README.md) or
[Xclipse](../../graphics/xclipse/README.md).
