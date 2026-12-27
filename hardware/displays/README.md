[Field guide](../../README.md) / [Hardware](../README.md)

# Displays: refresh rates, monitors and frame timing

Panels that run slower than they can, and monitors that turn off.

| Symptom | Devices | Fix |
|---|---|---|
| [A monitor turns off when the tablet gets hot, and stays off](monitor-stays-off-after-heat.md) | YLE-W09 | In Android: enable it again after cooling (not tried). **Workarounds for users:** let it cool, then enable the display in Settings or reconnect the cable |
| [The panel stays at 30 Hz while you type](idle-windows-hold-panel-at-30-hz.md) | TB522FU | In the app: clear an idle window's low rate (not measured) |
| [A monitor goes black whenever an app starts or stops drawing](monitor-goes-black-when-app-sets-display-mode.md) | Not recorded | In the app: set a display mode only on the built-in screen (no test recorded). **Workarounds for users:** move the window to the tablet |
| [A mirrored screen runs at 60 Hz on a faster panel](mirrored-screen-stuck-at-60-hz.md) | TB336FU, TB710FU | In the mirroring tool: request the panel's highest rate |
| [A remote view stays one key press behind on a fast panel](mirrored-screen-one-change-behind.md) | TB710FU | In the mirroring tool: request the panel's highest rate |
| [A 60 fps video gets stuck at 30 fps](video-locks-panel-at-30-hz.md) | TB710FU | In the app: take the video's rate from the decoder |
| [One window's 60 Hz request drops the whole app to 48 fps](frame-rate-request-slows-whole-app.md) | TB710FU | In the app: use `preferredDisplayModeId` instead |
| [Gboard's floating toolbar is jerky while you drag it](gboard-floating-toolbar-drags-at-30-fps.md) | TB522FU | Partial. In the app: drop low rate requests (not checked) |
| [The panel drops from 90 to 60 Hz while you scroll a page with no video](scrolling-mistaken-for-video.md) | SM-X610 | Just after input, don't infer video from regular frame timing alone |
| [Scrolling is slow with several windows open](covered-layers-slow-window-composition.md) | TB522FU, SM-X610 | Partial. In the app: hide covered layers. **Workarounds for users:** close or minimize windows |
| [Limiting queued frames adds 66 ms of delay](egl-backpressure-adds-latency.md) | TB522FU | In the app: leave back pressure off |
| [The mouse pointer moves at 30 Hz over a still window](mouse-pointer-moves-at-30-hz-over-still-window.md) | TB710FU | In the app: ask for a fast rate while the mouse moves |

Seen on one maker's devices only:

- Honor: [the tablet ignores an app's refresh rate request](../../devices/honor/honor-yle-w09-refresh-rate-requests.md), and
  [a USB-C monitor flashes black](../../devices/honor/honor-magicos-switches-monitor-refresh-rate.md)
- Lenovo: [ZUI undoes a refresh-rate limit set with adb](../../devices/lenovo/lenovo-zui-refresh-rate-setting-changes-by-itself.md)
- OPPO: [an app drops to 60 Hz while it is animating](../../devices/oppo/oppo-coloros-caps-animating-app-at-60-hz.md), and
  [the refresh rate callback misses changes](../../devices/oppo/oppo-coloros-refresh-rate-callback-misses-changes.md)
