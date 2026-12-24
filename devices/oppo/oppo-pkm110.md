---
kind: device
model: PKM110
---

# OPPO Reno13 (PKM110): known problems and fixes

📱 OPPO PKM110 · Android 16 (ColorOS 16) · Dimensity 8350 · Mali-G615 MC6, Arm driver r44p1

## Quirks of this device

Worst first.

| Problem | Fix |
|---|---|
| [ColorOS ends a long CPU-heavy program](oppo-coloros-kills-cpu-heavy-work-when-warm.md) while the phone is warm | None known. The log tells it apart from Android's process limit. **Workarounds for users:** cool the phone and use fewer threads (not tested) |
| [Some 5 GHz Wi-Fi networks don't show up](oppo-pkm110-misses-5-ghz-networks.md) | None known. **Workarounds for users:** set the access point to another channel, such as 36–48, which should help |
| [An app that animates drops to 60 Hz](oppo-coloros-caps-animating-app-at-60-hz.md) after about three seconds | None known. **Workarounds for users:** try the refresh rate setting **High** (not measured) |
| [The refresh rate callback reports 90 Hz while the panel runs at 60 Hz](oppo-coloros-refresh-rate-callback-misses-changes.md) | In the app: take the period from the frame timelines of `AChoreographer_postVsyncCallback` |
| [Screenshots of an app are black](../../android/windows-and-input/keyboard-no-chinese-or-emoji-in-password-type-field.md#black-screenshots-with-sogou) while the Sogou keyboard is open on a visible-password field | In the app: ask for plain text without suggestions |
| [The Sogou keyboard bobs up and down](../../android/windows-and-input/sogou-keyboard-pops-up-with-physical-keyboard.md) while you type on a physical keyboard | In the app: keep the keyboard away from the window (not tried on the phone). **Workarounds for users:** try another keyboard app, which may not do this (not tested) |
| [The first install of a new app over adb waits on the phone](oppo-coloros-adb-installs-and-permissions.md) | None known. **Workarounds for users:** go through ColorOS's install guide |

## Also affects it

- **Graphics:** [tessellated shapes are missing](../../graphics/mali/tessellation-draws-nothing-zink.md) ·
  [Windows games find no graphics device with DXVK](../../graphics/xclipse/dxvk-no-adapters-found-bc-textures.md) ·
  [Firefox's page goes black](../../graphics/mali/firefox-page-black-zink-render-pass-tracking.md) ·
  [textures have one colour](../../graphics/mali/textures-one-colour-zink-fixed-function.md) ·
  [lines and points disappear](../../graphics/mali/lines-points-missing-face-culling.md) ·
  [brightness and transparency are swapped](../../graphics/mesa/luminance4-alpha4-swapped.md) ·
  [exported memory has no file descriptor](../../graphics/mali/vkgetmemoryfdkhr-success-without-fd.md) ·
  [shared buffers read as garbage](../../graphics/mali/ahardwarebuffer-afbc-read-as-linear.md) ·
  [drawing with `ANativeWindow_lock` costs up to 10 ms per frame](../../android/display-and-capture/anativewindow-lock-slow-use-surface-layers.md) ·
  [a buffer's first file descriptor isn't the picture](../../graphics/mali/ahardwarebuffer-first-descriptor-is-not-the-picture.md) ·
  [windows without compression cost more GPU time](../../android/display-and-capture/window-buffers-uncompressed-more-gpu-work.md) ·
  [Zink doesn't start with Mesa 26.2](../../graphics/mesa/zink-26-2-needs-maintenance5.md) ·
  [OpenGL runs on the CPU without `nullDescriptor`](../../graphics/mali/zink-software-rendering-no-null-descriptor.md) ·
  [Chrome's GPU process exits with "Requested version is not supported"](../../graphics/mali/chrome-gpu-process-exits-no-vertex-divisor.md) ·
  [rusticl finds no OpenCL device](../../graphics/mesa/rusticl-opencl-no-device-zink.md) ·
  [Unigine Heaven is white](../../graphics/mesa/unigine-heaven-white-scene-extension-directive.md)
- **Video:** [HDR video makes the browser flash](../../graphics/mali/hdr-video-browser-flicker.md) ·
  [ten-bit video is slightly off](../../graphics/mali/ten-bit-video-codes-too-high.md) ·
  [every video frame fails to import](../../graphics/mali/video-frames-fail-nonzero-plane-offset.md) ·
  [WebRTC video from a canvas is stuck at 640×360 in Chrome](../../graphics/mesa/chrome-webrtc-stuck-at-360p-invalid-linear-modifier.md) ·
  [a VA-API driver gets no frame from MediaTek's AV1 decoder](../../graphics/video-codecs/vaapi-driver-works-in-ffmpeg-fails-in-chrome.md) ·
  [Chrome doesn't use the hardware H.264 encoder](../../graphics/video-codecs/chrome-software-encoding-mediatek-h264-vbr-only.md) ·
  [4K video takes about 630 MB more graphics memory](../../linux/apps/chrome-4k-video-graphics-memory.md) ·
  [a command-line tool using MediaCodec crashes when it exits](../../android/video/app-process-tool-crashes-at-exit-after-mediacodec.md) ·
  [a remote screen lags by seconds on slow Wi-Fi](../../android/video/remote-screen-lags-seconds-on-slow-wifi.md) ·
  [FFmpeg's `h264_v4l2m2m` encoder loses the last frames](../../graphics/video-codecs/ffmpeg-v4l2m2m-encoder-loses-last-frames.md) ·
  [AV1 hardware decoding in FFmpeg is slower than software on a MediaTek phone](../../graphics/video-codecs/mediatek-av1-slow-one-frame-at-a-time.md) ·
  [MediaTek's encoder never sends the codec configuration](../../graphics/video-codecs/mediatek-encoder-no-codec-config-prepend.md) ·
  [MediaTek's encoder drops to 6 frames per second when `operating-rate` is set](../../graphics/video-codecs/mediatek-encoder-stalls-operating-rate.md) ·
  [MediaCodec keeps too few input buffers without callbacks](../../android/video/mediacodec-input-buffers-fixed-synchronous-ndk.md) ·
  [video is 1088 lines high instead of 1080](../../android/video/mediacodec-output-size-unknown-before-first-frame.md) ·
  [hardware video decoding still takes most of a CPU core](../../android/video/hardware-decoding-high-cpu-byte-buffers.md)
- **Sound:** [the microphone records silence](../../android/audio/microphone-records-silence.md) ·
  [audio crackles while the system is busy](../../linux/system/pipewire-audio-crackles-when-system-is-busy.md) ·
  [sound plays at half speed when AAudio's callback drives the audio engine](../../android/audio/sound-half-speed-graph-driven-by-callback.md)
- **Input:** [no Chinese or emoji in terminal and remote-desktop apps](../../android/windows-and-input/keyboard-no-chinese-or-emoji-in-password-type-field.md) ·
  [a menu closes as soon as you click it](../../android/windows-and-input/menu-closes-on-mouse-click-hover-exit.md)
- **Battery:** [charging shows negative or zero watts](../../hardware/cpu-and-thermal/battery-power-negative-or-zero-watts.md)
- **Programs inside an Android app:** [killed by the 32-process limit](../../android/app-sandbox/processes-killed-sigkill-phantom-process-limit.md) ·
  ["Permission denied" from docker, sudo or sshd](../../android/app-sandbox/permission-denied-where-linux-programs-expect-unsupported.md) ·
  [Chrome's GPU process exits once libpci3 is installed](../../android/app-sandbox/chrome-gpu-process-exits-libpci-installed.md) ·
  [`epoll_wait` returns EINTR after a pause](../../android/app-sandbox/epoll-wait-eintr-after-app-was-frozen.md) ·
  [Wine reports "noexec filesystem?"](../../android/app-sandbox/wine-noexec-filesystem-mprotect-eacces.md) ·
  [a permission or fingerprint prompt hides behind the app's own window](../../android/app-sandbox/permission-or-fingerprint-prompt-hidden-behind-app-window.md) ·
  [programs started with `run-as` survive an app update and keep their ports](../../android/app-sandbox/processes-started-with-run-as-hidden-and-keep-ports.md) ·
  [containers, Flatpak and AppImages fail: no namespaces, mounts or FUSE](../../android/app-sandbox/containers-flatpak-fail-no-namespaces-mount-fuse.md) ·
  [`podman` hangs after the app was killed](../../android/app-sandbox/podman-hangs-after-app-was-killed-stale-locks.md) ·
  [VPN clients can't create `tun0`](../../android/app-sandbox/linux-vpn-client-cannot-create-tun0.md) ·
  [Landlock is missing](../../android/app-sandbox/landlock-enosys-on-android-kernels.md) ·
  [OpenCL doesn't load in a native program](../../android/app-sandbox/opencl-library-not-accessible-for-namespace.md)
- **Linux programs:** [Go programs crash](../../linux/system/go-programs-crash-under-seccomp-sigsys-handler.md) ·
  [LibreOffice crashes at its first start](../../linux/apps/libreoffice-gtk4-crashes-on-first-start.md) ·
  [LibreOffice's "Document in Use" dialog is hidden](../../linux/x11-and-wayland/libreoffice-document-in-use-dialog-hidden.md) ·
  under FEX: [Electron finds no Vulkan driver](../../linux/fex-and-wine/fex-bundled-vulkan-loader-finds-no-driver.md),
  [`/proc` is empty](../../linux/fex-and-wine/fex-empty-proc-breaks-chrome-in-x86-rootfs.md),
  [x86 Chrome starts the ARM64 one](../../linux/fex-and-wine/fex-x86-chrome-starts-arm64-chrome.md) ·
  [PostgreSQL fails with "could not create shared memory segment: Function not implemented"](../../linux/apps/postgresql-shmget-function-not-implemented.md) ·
  [`lvcreate` fails with "No buffer space available"](../../linux/system/large-socket-messages-fail-enobufs.md) ·
  [`systemctl --user` fails, or sockets disappear, when systemd runs without logind](../../linux/system/systemctl-user-fails-without-logind.md) ·
  [a page's fullscreen button does nothing in Chrome](../../linux/x11-and-wayland/chrome-wayland-page-fullscreen-does-nothing.md) ·
  [Chrome never loads a page with a new profile](../../linux/apps/chrome-stuck-loading-hidden-keyring-dialog.md) ·
  [Flatpak installs fail without FUSE](../../linux/system/flatpak-could-not-unmount-revokefs-fuse.md) ·
  [`fusermount3 -u` fails with "failed to open /etc/mtab"](../../linux/system/fusermount3-lvresize-fail-without-etc-mtab.md) ·
  [Flatpak apps open 25 seconds late](../../linux/system/flatpak-pipewire-apps-start-25-seconds-late-rtkit.md) ·
  [Flatpak apps find no GPU driver](../../graphics/mesa/flatpak-zink-failed-to-choose-pdev.md) ·
  [ARM64 Wine can't start 32-bit programs](../../linux/fex-and-wine/wine-arm64-32-bit-programs-kernel32-c0000135.md) ·
  [x86-64 Wine under FEX crashes with 32-bit programs](../../linux/fex-and-wine/fex-x86-wine-runs-no-32-bit-windows-programs.md) ·
  [x86-64 Wine under FEX doesn't find `kernel32.dll`](../../linux/fex-and-wine/fex-x86-wine-kernel32-not-found-drive-z.md) ·
  [Wine opens no windows on Wayland](../../linux/fex-and-wine/wine-wayland-cannot-create-window-libxkbregistry.md) ·
  [every seccomp filter makes system calls slower](../../linux/system/seccomp-filters-slow-every-system-call.md) ·
  [no typing after an X11 dialog closes](../../linux/x11-and-wayland/no-keyboard-input-after-x11-dialog-closes.md) ·
  [Firefox for Linux doesn't use the hardware video encoder](../../linux/apps/firefox-no-hardware-video-encoding.md)
- **adb and tools:** [a helper started over adb doesn't notice a lost connection](../../android/adb-and-build-tools/adb-helper-keeps-running-after-disconnect.md)

## Seen, not explained

| What was seen | Version | What is known |
|---|---|---|
| Browsers for Linux drop many frames of 1080p video at 60 fps. Chrome dropped 163–253 of about 1,050, Firefox 180–432 of about 800 | Android 16 (ColorOS 16), Mesa Zink, 5 October 2026 | VP9 and AV1. The decoder kept up, and decoding on the CPU dropped about as many. So drawing is the slow part, at about 45 frames per second |
| Lines are missing from an app's log | ColorOS 16 | ColorOS drops an app's log lines above a quota. A missing line doesn't prove that the code didn't run |
| The adb shell can't read `/proc/diskstats` | ColorOS 16 | `pgpgin` and `pgpgout` in `/proc/vmstat` are readable and count the data read and written |

## Not affected

- [HDR video that brightens the whole window](../../android/display-and-capture/hdr-video-brightens-whole-window.md):
  only the video got brighter here.
- [Black Chrome and Firefox windows on Mali-G68](../../graphics/mali/chrome-firefox-black-windows-dynamic-state.md)
- [The wrong mipmap level with a negative level and a bias](../../graphics/mali/wrong-mip-level-negative-lod-with-bias.md)
- [The GPU process crash on Arm r54p1](../../graphics/mali/gpu-process-crash-r54p1-instance-dispatch.md):
  driver r44p1 ran without the change.
- [A touchpad that sends nothing while an app captures the pointer](../lenovo/lenovo-zui-touchpad-no-events-pointer-capture.md)
- [A window that disappears when it is restored](oppo-coloros-13-restored-window-is-invisible.md), seen on
  ColorOS 13
