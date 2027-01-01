---
kind: device
model: CPH2343
---

# OPPO Reno8 Lite 5G (CPH2343): known problems and fixes

📱 OPPO CPH2343 · Android 13 (ColorOS 13), kernel 5.4 · Snapdragon 695 · Adreno 619, Qualcomm driver 512.530

The screen runs at 60 Hz only.

## Quirks of this device

Worst first.

| Problem | Fix |
|---|---|
| [The whole phone restarts](../../graphics/adreno/chrome-hdr-video-restarts-phone-adreno-619.md) while Chrome for Linux plays a 10-bit or HDR video | In Turnip: clear old compression flags. **Workarounds for users:** play an 8-bit version, or run Chrome without the GPU |
| [Wireless debugging disconnects when the phone is locked](oppo-wireless-debugging-stops-when-locked.md) | None known. **Workarounds for users:** keep **USB debugging** on as well |
| [A window disappears when it is restored](oppo-coloros-13-restored-window-is-invisible.md) to a floating window | In the app: stay full screen |
| [The status bar is black with unreadable dark icons](oppo-android-13-black-status-bar-native-layer.md) | In the app: create the layer with Java's `SurfaceControl` |
| [adb can't grant permissions, and installs wait for a tap](oppo-coloros-adb-installs-and-permissions.md) | None known. **Workarounds for users:** answer on the phone |
| [`grep -m 1 -A` prints only the match](oppo-android-13-grep-m1-drops-context-lines.md), without the lines after it | In the script: cut the output with `head`, or use `awk` |

## Also affects it

- **Apps and installs:** [an app or an install freezes in the background](../honor/honor-magicos-freezes-running-app.md) ·
  [the camera picture stops when a second app opens the camera](../../android/video/camera-stops-when-second-app-opens-it.md)
- **Graphics:** [windows are drawn by the GPU instead of the display hardware](../../android/display-and-capture/surfaceflinger-client-composition.md) ·
  [Zink doesn't start with Mesa 26.2](../../graphics/mesa/zink-26-2-needs-maintenance5.md) ·
  [small CPU updates to an `AHardwareBuffer` take 3.5 ms](../../android/display-and-capture/ahardwarebuffer-cpu-writes-slow-write-often.md) ·
  [drawing with `ANativeWindow_lock` costs 6 ms per frame](../../android/display-and-capture/anativewindow-lock-slow-use-surface-layers.md) ·
  [Chrome loses the GPU after a Mesa update when a patched Mesa replaced only some files](../../graphics/mesa/patched-mesa-loses-gpu-after-distribution-update.md) ·
  [OpenGL runs on the CPU with Qualcomm's driver](../../graphics/mesa/zink-software-rendering-no-timeline-semaphore-adreno-619.md) ·
  [Turnip can't create a swapchain in a container](../../graphics/mesa/turnip-swapchain-out-of-device-memory-dma-heap.md) ·
  [Vulkan is slow in `MAILBOX` mode](../../android/display-and-capture/vulkan-mailbox-ten-times-slower-buffers-return-late.md) ·
  [`ocl-icd` skips the OpenCL library](../../graphics/adreno/opencl-icd-qualcomm-library-skipped.md) ·
  [rusticl finds no OpenCL device](../../graphics/mesa/rusticl-opencl-no-device-zink.md)
- **Video:** [a 4K decoder fails to start with -10000, though the phone's codec file lists 4K](../../graphics/video-codecs/decoder-size-limit-lower-than-vendor-xml.md) ·
  [a V4L2 client misses the last frames of a VP9 clip](../../graphics/video-codecs/v4l2-vp9-missing-last-frames.md) ·
  [video is 1088 lines high instead of 1080](../../android/video/mediacodec-output-size-unknown-before-first-frame.md) ·
  [Chrome 159 shows too few frames when playing two H.264 videos together](../../linux/apps/two-videos-freeze-chromium-vaapi-lock.md) ·
  [hardware video decoding still takes most of a CPU core](../../android/video/hardware-decoding-high-cpu-byte-buffers.md) ·
  [an app that shares the screen stops responding when the phone is rotated](../../android/display-and-capture/app-freezes-when-rotating-during-screen-share.md) ·
  [Android asks twice for permission when Chrome for Linux shares once](../../android/display-and-capture/two-capture-dialogs-one-chrome-share.md)
- **Input:** [Gboard types 7 instead of &](../../android/windows-and-input/gboard-types-7-instead-of-ampersand.md) ·
  [a whole pane turns grey after a key press](../../android/windows-and-input/focus-highlight-greys-whole-pane.md) ·
  [Gboard corrects the wrong word after a click](../../android/windows-and-input/gboard-corrects-wrong-word-after-caret-moves.md) ·
  [a uinput keyboard types nothing on Android 13](../../android/windows-and-input/virtual-uinput-keyboard-types-nothing-android-13.md)
- **Programs inside an Android app:** [programs die with "Bad system call"](../../android/app-sandbox/programs-die-with-sigsys-bad-system-call.md) ·
  [GLib can't start programs](../../android/app-sandbox/close-range-einval-glib-cannot-start-programs.md) ·
  [terminal programs don't recognise their terminal](../../android/app-sandbox/terminal-programs-fail-glibc-2-42-tcgets2.md) ·
  ["Permission denied" from docker, sudo or sshd](../../android/app-sandbox/permission-denied-where-linux-programs-expect-unsupported.md) ·
  [Chrome's GPU process exits once libpci3 is installed](../../android/app-sandbox/chrome-gpu-process-exits-libpci-installed.md) ·
  ["Connection refused" on 127.0.0.1 for a server bound to `getLoopbackAddress()`](../../android/app-sandbox/connection-refused-127-0-0-1-getloopbackaddress-ipv6.md) ·
  ["Broken pipe" errors, and files only their owner can read, in programs an app started](../../android/app-sandbox/linux-programs-from-android-app-ignore-sigpipe.md) ·
  [a permission or fingerprint prompt hides behind the app's own window](../../android/app-sandbox/permission-or-fingerprint-prompt-hidden-behind-app-window.md) ·
  [`FileObserver` gets no events and reports no error](../../android/storage-and-usb/fileobserver-receives-no-events.md) ·
  [containers, Flatpak and AppImages fail: no namespaces, mounts or FUSE](../../android/app-sandbox/containers-flatpak-fail-no-namespaces-mount-fuse.md) ·
  [Chrome stops with "No usable sandbox!"](../../android/app-sandbox/chrome-electron-no-usable-sandbox.md) ·
  [`ss` and `netstat` list no ports](../../android/app-sandbox/ss-netstat-lsof-show-no-sockets.md) ·
  [a server can't be reached until the first unlock](../../android/app-sandbox/server-unreachable-after-restart-until-unlock.md) ·
  [Landlock is missing](../../android/app-sandbox/landlock-enosys-on-android-kernels.md) ·
  [programs keep the CPU cores they started with](../../hardware/cpu-and-thermal/build-keeps-cores-it-started-with-cpuset.md) ·
  [its temperature limits are printed in an older format](../../hardware/cpu-and-thermal/thermal-thresholds-differ-dumpsys-formats.md) ·
  [OpenCL doesn't load in a native program](../../android/app-sandbox/opencl-library-not-accessible-for-namespace.md)
- **Linux programs and files:** [crash in `eglCreateContext` with LLVM 22.1.2](../../graphics/mesa/arm64-llvmpipe-stack.md) ·
  [GTK3 apps ignore the keymap](../../linux/x11-and-wayland/gtk3-ignores-compositor-keymap-before-linux-6-7.md) ·
  [`setxattr` doesn't update a file's change time](../../linux/file-systems/file-change-time-not-updated-by-setxattr-f2fs.md) ·
  [`utimensat` with `AT_EMPTY_PATH` fails with `EINVAL`](../../linux/system/utimensat-at-empty-path-einval-before-linux-5-8.md) ·
  [SSH stops with "Connection timed out during banner exchange"](../../linux/system/ssh-times-out-during-banner-exchange-ipqos-ef.md) ·
  [PostgreSQL fails with "could not create shared memory segment: Function not implemented"](../../linux/apps/postgresql-shmget-function-not-implemented.md) ·
  [`process_vm_readv` takes 1 to 10 ms at times in programs with many threads](../../linux/system/process-vm-readv-stalls-behind-mmap-lock.md) ·
  [tapping a button does nothing in X11 apps](../../linux/x11-and-wayland/finger-taps-do-not-click-x11-apps-xwayland.md) ·
  [Wine or Samba needs folders that ignore upper and lower case](../../linux/file-systems/case-insensitive-folders-in-android-app-casefold.md) ·
  [GTK apps abort at their first icon](../../linux/system/gtk-apps-abort-glycin-bwrap-loader-exited-early.md) ·
  ["Error sending credentials" from GTK programs](../../linux/system/gdbus-error-sending-credentials-not-permitted.md) ·
  [Flatpak apps find no GPU driver](../../graphics/mesa/flatpak-zink-failed-to-choose-pdev.md) ·
  ["Unable to detect what device /dev/video0 is": a camera works in browsers but not in `v4l2-ctl`](../../linux/system/virtual-camera-not-found-without-sysfs-udev.md)
- **adb and tools:** [connect adb to the device it runs on, after the port has changed](../../android/adb-and-build-tools/connect-adb-to-the-same-device.md) ·
  [`ln` says "Permission denied" in `/data/local/tmp`](../../android/adb-and-build-tools/ln-permission-denied-data-local-tmp.md) ·
  [network traffic is counted twice from `/proc/net/dev`](../../android/adb-and-build-tools/network-traffic-counted-twice-proc-net-dev.md) ·
  [turn on Wireless debugging after a restart, before the phone is unlocked](../../android/adb-and-build-tools/turn-on-wireless-debugging-before-first-unlock.md)

## Seen, not explained

| What was seen | Version | What is known |
|---|---|---|
| `close_range` returns EINVAL | Android 13, kernel 5.4 | Whether the kernel or Android's filter for apps answers isn't known. [What it breaks, and a way round](../../android/app-sandbox/close-range-einval-glib-cannot-start-programs.md) |
| Multicast to a temporary link-local IPv6 group doesn't arrive from another phone on the same Wi-Fi | Android 13, 29 November 2026 | One packet per case, with and without a multicast lock. Direct IPv6 worked, and so did the standard mDNS and SSDP groups. The network or the phone may be at fault |
| 1080p video at 60 fps stutters in browsers for Linux. Chrome dropped 476 of 1,023 frames (VP9), and Firefox 324 of 332 | Android 13, Mesa Turnip, 1 October 2026 | One run each; not looked into. Video at 30 fps played |
| `adb shell input keyevent` with Home, Back or Recents does nothing while the phone sleeps | Android 13, 12 December 2026 | `KEYCODE_WAKEUP` does wake it, to the lock screen |
| The adb shell can't read `/sys/class/power_supply` | Android 13 | `adb shell dumpsys battery` works |
| `ggml-vulkan` (llama.cpp) doesn't use the GPU | Qualcomm and Turnip drivers, 6 October 2026 | It needs 16-bit storage buffers, which neither driver offers here. The CPU version works |

## Not affected

- [Screen sharing tinted by a night light](../../android/display-and-capture/screen-share-tinted-by-night-light.md)
- [White video in Chrome with Mesa 26.2](../../graphics/xclipse/chrome-white-video-mesa-26-2.md)
- [Remote clicks that go to the monitor](../../android/windows-and-input/remote-mouse-clicks-go-to-monitor.md):
  on Android 13 the tested tool always names the display.
- [Floating Gboard that blocks the bottom edge](../lenovo/lenovo-zui-gboard-blocks-bottom-edge.md)
