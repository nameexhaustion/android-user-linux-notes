---
kind: device
model: SM-S731B
---

# Samsung Galaxy S25 FE (SM-S731B): known problems and fixes

📱 Samsung SM-S731B · Android 17 (One UI 9), kernel 6.1 · Exynos 2400 · Xclipse 940, driver SPAL 25.3.3

## Quirks of this device

Worst first.

| Problem | Fix |
|---|---|
| [Taps pass through a floating window](samsung-one-ui-floating-window-gets-no-taps.md) to the app behind it | In the app: put a transparent buffer on the window's own surface |
| [Screen mirroring over adb stays black](samsung-nullpointerexception-getdisplayinfo-shell-tool.md) with a `NullPointerException` | In the tool: give its `ActivityThread` a `ConfigurationController`. **Workarounds for users:** update the tool; scrcpy's current source has the fix |
| [Remote control clicks land on the monitor](../../android/windows-and-input/remote-mouse-clicks-go-to-monitor.md) in DeX | In the tool: tie the mouse to a display |
| [A shortcut pinned to the DeX taskbar opens on the phone](samsung-dex-taskbar-shortcut-opens-on-phone.md) | None known. **Workarounds for users:** click the DeX desktop first, which should help |
| [A window jumps in DeX](../../android/windows-and-input/window-jumps-when-app-raises-it-desktop-mode.md) when a shortcut brings it back | In the app: keep the helper activity out of desktop windowing |
| [An empty window appears under an app's panel](../../android/windows-and-input/empty-window-under-translucent-panel-desktop-mode.md) in DeX | In the app: show the panel without an activity |
| [A window goes dark when it is maximized or restored](samsung-dex-window-darkens-on-maximize.md) in DeX | In the app: restoring can be fixed, maximizing can't yet |
| [Chinese candidates don't appear at the text cursor](samsung-keyboard-candidates-ignore-cursor.md) in Samsung Keyboard | None confirmed. In the app: report the cursor's position when the keyboard asks |
| [Wireless debugging is on but "Unavailable"](samsung-wireless-debugging-unavailable-after-restart.md) after a restart | In an app: turn the setting off and on once Wi-Fi is connected. **Workarounds for users:** do the same by hand |
| [The proximity sensor doesn't react to a hand](samsung-proximity-sensor-ignores-a-hand.md) | In the app: offer a button or a double tap instead |

## Also affects it

- **Windows and monitors:** [a transparent caption turns black in DeX](../../android/windows-and-input/transparent-caption-turns-black.md) ·
  [a mirrored monitor shows one flat brown](../../android/display-and-capture/mirrored-monitor-flat-brown-app-overlay.md) ·
  [floating windows are drawn by the GPU](../../android/display-and-capture/surfaceflinger-client-composition.md) ·
  [a drag between two windows of an app never ends](../../android/windows-and-input/drag-between-own-windows-ignored-or-never-ends.md)
- **Graphics:** [Windows games find no graphics device with DXVK](../../graphics/xclipse/dxvk-no-adapters-found-bc-textures.md) ·
  [some textures look blocky](../../graphics/mesa/linear-filtering-returns-one-texel.md) ·
  [brightness and transparency are swapped](../../graphics/mesa/luminance4-alpha4-swapped.md) ·
  [Zink doesn't start with Mesa 26.2](../../graphics/mesa/zink-26-2-needs-maintenance5.md) ·
  [Vulkan fails in a Flatpak or bubblewrap sandbox](../../graphics/xclipse/vulkan-incompatible-driver-inside-sandbox.md) ·
  [Chrome loses the GPU after a Mesa update when a patched Mesa replaced only some files](../../graphics/mesa/patched-mesa-loses-gpu-after-distribution-update.md)
- **Video:** [white video in Chrome with Mesa 26.2](../../graphics/xclipse/chrome-white-video-mesa-26-2.md) ·
  [green and magenta stripes](../../graphics/xclipse/video-green-magenta-stripes.md)
- **Files:** [saving makes a copy named "name (1)"](../../android/storage-and-usb/saf-rename-or-create-makes-name-1-copy.md) ·
  [creating many files in one folder gets slower](../../android/storage-and-usb/saf-create-many-files-in-one-folder-gets-slower.md)
- **Linux programs in an app:** [Landlock is missing](../../android/app-sandbox/landlock-enosys-on-android-kernels.md) ·
  [only one processor temperature is shown](../../hardware/cpu-and-thermal/thermal-thresholds-differ-dumpsys-formats.md)
- **adb and tools:** [connect adb to the device it runs on, after the port has changed](../../android/adb-and-build-tools/connect-adb-to-the-same-device.md) ·
  [network traffic is counted twice from `/proc/net/dev`](../../android/adb-and-build-tools/network-traffic-counted-twice-proc-net-dev.md) ·
  [turn on Wireless debugging after a restart, before the phone is unlocked](../../android/adb-and-build-tools/turn-on-wireless-debugging-before-first-unlock.md) ·
  [a `ContentObserver` never fires in a helper started from adb shell](../../android/adb-and-build-tools/contentobserver-silent-in-adb-shell-helper.md)

## Seen, not explained

| What was seen | Version | What is known |
|---|---|---|
| Multicast to a temporary link-local IPv6 group doesn't arrive from another phone on the same Wi-Fi | Android 17, 29 November 2026 | One packet per case, with and without a multicast lock. Direct IPv6 worked, and so did the standard mDNS and SSDP groups. The network or the phone may be at fault |
| R8 textures 512 and 1,024 pixels wide show one mipmap level where two should blend | SPAL 25.3.3 through Mesa Zink, 26 November 2026 | Widths of 64 to 256 passed. A large RGBA8 texture failed too |
| A window maximized in DeX still counts as floating | One UI 9 | It keeps the `freeform` mode, and `requestFullscreenMode` was refused. Don't read "not full screen" as "not maximized". [More on how to tell](../lenovo/lenovo-zui-desk-mode-reports-maximized-window-wrongly.md) |
| The adb shell can't read `/sys/class/power_supply` | Android 17 | `adb shell dumpsys battery` works |

While DeX runs on a monitor, `adb shell screencap` needs `-d` and a display number from
`dumpsys SurfaceFlinger --display-id`.

## Not affected

- Hardware video decoding itself: 396 frames of 11 short clips (H.264, HEVC, VP9 and AV1, up to 4K and ten-bit) matched
  software decoding exactly on 26 November 2026. A browser can still
  [read the pictures wrongly](../../graphics/xclipse/video-green-magenta-stripes.md).
- ["Bad system call" from `openat2`](../../android/app-sandbox/programs-die-with-sigsys-bad-system-call.md): the call
  works from an app here (Android 17, kernel 6.1.162).
- [Wrong battery power](../../hardware/cpu-and-thermal/battery-power-negative-or-zero-watts.md): the current is in
  microamps, as Android documents it.
- [Extra delay from EGL back-pressure](../../hardware/displays/egl-backpressure-adds-latency.md): no frames were
  dropped to begin with.
- [Floating Gboard that blocks the bottom edge](../lenovo/lenovo-zui-gboard-blocks-bottom-edge.md)
