---
kind: device
model: TB522FU
---

# Lenovo TB522FU: known problems and fixes

▤ Lenovo TB522FU · Android 16 (ZUXOS 2.0), later Android 17 (ZUXOS 2.5) · Snapdragon 8 Elite · Adreno 830, driver 512.800.76

Sold as the Legion Y900 13. Lenovo's support site lists the same model number as Yoga Tab Plus Gen 2. The driver version was read on Android 16. Lenovo calls newer versions of ZUI "ZUXOS".

## Quirks of this device

Worst first.

| Problem | What helps |
|---|---|
| [Android restarts after a two-finger touch while a monitor is connected](lenovo-tb522fu-two-finger-touch-restarts-android.md) | None known. **Workarounds for users:** save your work before you connect or disconnect a monitor |
| [Swiping one window away in Recents ends the whole app](lenovo-zui-recents-swipe-ends-whole-app.md) | Close windows from the app itself |
| [In Desk mode, closing an app's last window on one screen, or unplugging the monitor, ends the whole app](lenovo-zui-desk-mode-closing-last-window-ends-app.md) | In the app: keep a hidden window on each screen. **Workarounds for users:** bring its windows back to the tablet before you unplug |
| [Tapping an app's icon on the other screen restarts the app](lenovo-zui-icon-on-other-screen-restarts-app.md) | In the app: offer your own way to open it on the other screen. **Workarounds for users:** tap the icon on the screen the app is on |
| [Opening an app on the tablet closes its windows on the monitor](lenovo-zui-opening-app-closes-its-monitor-windows.md) | In the app: add ZUI's own marker to the launch |
| [A stopped app doesn't answer when another app asks for its data](lenovo-zui-blocks-background-start-of-stopped-app.md) | In the app that asks: start one of the target's activities first. **Workarounds for users:** open the app from its icon first |
| [Dragging a window turns the desktop around it black](lenovo-zui-dragging-window-turns-desktop-black.md) | In the app: use a translucent `SurfaceView` and one-pixel fills |
| [Floating windows always open at the same size](lenovo-zui-floating-window-ignores-requested-size.md) | None known. **Workarounds for users:** turn Desk mode on, or drag a bottom corner |
| [Windows opened while Desk mode starts, or a monitor is plugged in, get the wrong size and come to the front](lenovo-zui-windows-opened-during-desk-mode-switch-misplaced.md) | Partial, in the app: wait, check where each window landed, and replace a misplaced one |
| [A window that resizes itself keeps its old frame and shadow in Desk mode](lenovo-zui-resized-window-keeps-old-frame.md) | In the app: open it at its final size. **Workarounds for users:** drag the window by its title bar |
| [An app's own full-screen button does nothing in a floating window](lenovo-zui-refuses-full-screen-from-floating-window.md) | In the app: open a new full-screen task after a refusal. **Workarounds for users:** use the button in ZUI's title bar |
| [A split-screen app opens on top of the other one while a monitor shows a window](lenovo-zui-split-screen-opens-on-same-side.md) | None known. **Workarounds for users:** minimize every window on the monitor first |
| [The Recents key opens Recents on the monitor](lenovo-zui-recents-key-opens-on-monitor.md) | None known. **Workarounds for users:** swipe up from the tablet's bottom edge and hold |
| [The status bar and taskbar stay on top of a full-screen overlay in Desk mode](lenovo-zui-desk-bars-stay-over-full-screen-overlay.md) | In the app: use a normal window instead of an overlay. **Workarounds for users:** press **⤢** in its title bar |
| [The wallpaper stays dark behind a see-through app after Desk mode](lenovo-zui-wallpaper-dark-behind-translucent-window.md) | In the app: use an opaque background. **Workarounds for users:** make the window float, then maximize it again |
| [A see-through floating window shows flat grey](lenovo-zui-translucent-floating-window-shows-grey.md) | In the app: only the colour can be chosen |
| [The Esc key acts as Back](lenovo-zui-escape-acts-as-back.md) | In the app: treat a Back with scan code 1 as Esc (not tried). **Workarounds for users:** change the Esc key in Android's keyboard settings |
| [The launcher keeps one CPU core busy in Desk mode](lenovo-zui-launcher-uses-full-cpu-core-in-desk-mode.md) | None known. **Workarounds for users:** partial: switch Recents to two rows with adb, then leave and re-enter Desk mode (not measured) |
| [In Desk mode, an app is told the wrong state or position for its maximized window](lenovo-zui-desk-mode-reports-maximized-window-wrongly.md) | In the app: compare the window's size, not its position or mode |
| [ZUI undoes a refresh-rate limit set with adb](lenovo-zui-refresh-rate-setting-changes-by-itself.md) | None known. **Workarounds for users:** try another setting than **Intelligent** (not tested) |
| [The proximity sensor reports "near" by itself at unlock](lenovo-tb522fu-proximity-near-at-unlock.md) | In the app: act only after two seconds of "near" (not tested) |
| [The battery's voltage sensor reports "Shutdown" on a healthy tablet](lenovo-tb522fu-battery-voltage-sensor-reports-shutdown.md) | In the monitoring app: ignore it unless the value has passed the sensor's threshold |

## Also affects it

### Windows and input

| What you notice | What helps |
|---|---|
| [A window's caption turns black when the app makes it transparent](../../android/windows-and-input/transparent-caption-turns-black.md) | In the app: colour the window from its top edge |
| [An empty window appears under an app's panel in Desk mode](../../android/windows-and-input/empty-window-under-translucent-panel-desktop-mode.md) | In the app: show the panel without an activity |
| [An app flashes black when it opens or comes back](../../android/windows-and-input/surfaceview-window-flashes-black-on-open.md) | In the app: cover the `SurfaceView` until its first frame (not confirmed by eye) |
| [A whole pane or menu turns grey after a key press](../../android/windows-and-input/focus-highlight-greys-whole-pane.md) | In the app: turn off the default focus highlight on the large view |
| [A two-finger touchpad swipe selects text](../../android/windows-and-input/two-finger-swipe-selects-text.md) | In the app: read the two-finger classification and scroll |
| [A remote-control app's forwarded swipe flings backwards from the edge](../../android/windows-and-input/swipe-flings-backwards-position-clamped-at-edge.md) | In the app: keep the travel past the edge and check the direction at release |
| [With a monitor connected, a remote control's clicks land on the monitor](../../android/windows-and-input/remote-mouse-clicks-go-to-monitor.md) | In the tool: tie the virtual mouse to the display it shows |
| [A mouse's Back and Forward buttons do nothing](../../android/windows-and-input/mouse-side-buttons-arrive-as-keys.md) | In the app: handle them as keys too |
| [A dotted "OBJ" box ends a shortened line of text](../../android/windows-and-input/obj-box-in-ellipsized-text.md) | Harmless. In the app: don't cut inside an icon |
| [The Back gesture also presses something at the edge of the app](../../android/windows-and-input/back-gesture-also-presses-app-at-screen-edge.md) | In the app: hold back a finger that lands in the gesture zone (not tested) |
| [A keyboard's arrow keys act as a game controller's D-pad](../../android/windows-and-input/keyboard-arrow-keys-act-as-gamepad-d-pad.md) | In the app: look at the scan code (tested with simulated devices) |
| [The status bar turns black when a transparent activity opens over an app](../../android/windows-and-input/status-bar-black-under-transparent-activity.md) | In the app: a Material-based transparent theme with transparent bars (not run on a device) |
| [A closed section of an app stays visible after its fade is cut short](../../android/windows-and-input/view-stays-visible-after-interrupted-fade.md) | In the app: set the visibility again when the transition ends or is cancelled (not tried on the device) |
| [Clicks from a virtual mouse or a touchpad tap do nothing in one app](../../android/windows-and-input/clicks-do-nothing-without-button-press-event.md) | In the app: take clicks without `ACTION_BUTTON_PRESS` (not tested on a device). **Workarounds for users:** use a real mouse |
| [A held key keeps repeating after another app opens on the second display](../../android/windows-and-input/held-key-repeats-after-switching-to-app-on-other-display.md) | In the app: release keys in `onTopResumedActivityChanged(false)` (not tested on a device). **Workarounds for users:** go back to the window |

### Display and performance

| What you notice | What helps |
|---|---|
| [A mirrored monitor shows one flat dark brown](../../android/display-and-capture/mirrored-monitor-flat-brown-app-overlay.md) | Turn off the app that tints the screen, or switch the monitor to Extend |
| [Scrolling is slow with several windows open](../../hardware/displays/covered-layers-slow-window-composition.md) | Partial: close or minimize windows |
| [The screen stays at 30 Hz while you type](../../hardware/displays/idle-windows-hold-panel-at-30-hz.md) | In the app: ask for a low rate only in the focused window (not measured) |
| [Gboard's floating toolbar becomes jerky while you drag it](../../hardware/displays/gboard-floating-toolbar-drags-at-30-fps.md) | Partial, in the app: drop low refresh-rate requests while the keyboard shows |
| [Drawing lags behind after an app limits its queued frames](../../hardware/displays/egl-backpressure-adds-latency.md) | In the app: leave that limit off for interactive windows |
| [The CPU runs at half speed while Android reports no throttling](../../hardware/cpu-and-thermal/cpu-limits-while-thermal-status-none.md) | None found. Read the clock limits instead of the thermal status |
| [A battery monitor shows negative watts while charging](../../hardware/cpu-and-thermal/battery-power-negative-or-zero-watts.md) | In the app: check the sign and unit first |
| [A mirroring tool misses display changes on Android 17](../../android/display-and-capture/display-listener-misses-changes-android-17.md) | In the tool: look up the listener's event constants by name |
| [Some frames submitted in time never appear](../../android/display-and-capture/frames-dropped-acquire-fence-still-pending.md) | If the buffer's fence is still pending near the deadline, target the next refresh |
| [A temperature monitor warns at the wrong time](../../hardware/cpu-and-thermal/thermal-thresholds-differ-dumpsys-formats.md) | In the app: read the device's own limits |

### Graphics and camera

| What you notice | What helps |
|---|---|
| [A camera preview turns almost white with a brightness effect](../../android/video/camera-preview-white-agsl-brightness-shader.md) | Turn the effect off. In the app, work on 0–1 or divide before multiplying |
| [Large HEVC key frames and bursts when scrolling starts, even at a low bitrate](../../graphics/video-codecs/qualcomm-hevc-large-key-frames-and-scroll-bursts.md) | In the sending app, allow for bursts when sizing the stream |
| [Text still loses detail after the app asks the HEVC encoder to reset the minimum QP](../../graphics/video-codecs/qualcomm-hevc-text-detail-after-qp-reset.md) | In the sending app, leave both minima unset from the start |
| [Qualcomm's HEVC encoder accepts a long-term reference request but leaves it out at variable bitrate](../../graphics/video-codecs/qualcomm-hevc-no-long-term-reference-vbr.md) | None known at variable bitrate. For a fresh picture, request a key frame |
| [Blender has no floor grid](../../graphics/adreno/blender-grid-missing-adreno-750.md) | Run OpenGL on Turnip |
| [Blender's grid is still missing with the fix for Adreno 750](../../graphics/adreno/blender-grid-missing-adreno-829.md) | Run Blender on Turnip or on the CPU |
| [Blender EEVEE renders are too dark](../../graphics/adreno/blender-eevee-world-light-too-dark.md) | Use OpenGL on Turnip, or Cycles |
| [Parts that a clip plane should cut away are still drawn](../../graphics/adreno/clip-planes-ignored-standalone-clipdistance.md) | Use Turnip |
| [An AGSL float gives the wrong result for a pixel but passes a test with a uniform](../../graphics/adreno/agsl-float-sampled-pixels.md) | Divide before multiplying and test with an image |
| [A shader takes the wrong branch](../../graphics/adreno/shader-or-not-wrong-result-512-800.md) | Use Turnip |
| [Programs crash in `eglCreateContext` with LLVM 22.1.2](../../graphics/mesa/arm64-llvmpipe-stack.md) | Update LLVM to 22.1.5 |

### Linux programs

| What you notice | What helps |
|---|---|
| [Firefox's tabs crash in a loop inside an Android app](../../android/app-sandbox/firefox-tabs-crash-memfd-reopen-eacces.md) | In the app that hosts it: answer the reopen with a duplicate of the descriptor |
| [X11 apps are far too large](../../linux/x11-and-wayland/x11-apps-oversized.md) | Remove `GDK_SCALE`, restart the app on the monitor, or resize its window |
| [An X11 Electron app stays too small after moving to a monitor](../../linux/apps/electron-x11-window-shrunk-after-monitor-change.md) | Make the window wider |
| [X11 apps can't open display `:0`](../../linux/x11-and-wayland/x11-apps-cannot-open-display-0-on-android.md) | Run the X server on another number, such as `:7` |
| [Obsidian from Flathub stays light when the system turns dark](../../linux/apps/obsidian-flatpak-stays-light-adwaita-dark-missing.md) | Give Flatpak apps the `Adwaita-dark` theme, then restart Obsidian |
| [Chrome Dev scrolls too little on a touchpad](../../linux/apps/chrome-dev-scrolls-less-on-touchpad.md) | Start it with `--disable-features=WaylandUnscaledTouchpadScrolling` |
| [adb's server aborts when a USB phone is plugged in](../../android/adb-and-build-tools/adb-server-aborts-with-libusb-usb-device.md) | Unset `ADB_LIBUSB` |
| [`lvcreate` fails with "No buffer space available"](../../linux/system/large-socket-messages-fail-enobufs.md) | Partial, in the program: send at most 64 KiB per message |
| ["Connection refused" on 127.0.0.1 for a server bound to `getLoopbackAddress()`](../../android/app-sandbox/connection-refused-127-0-0-1-getloopbackaddress-ipv6.md) | In the app: name 127.0.0.1 yourself |
| [A socket's read timeout returns 0 bytes instead of an exception](../../android/app-sandbox/socket-read-timeout-returns-zero-bytes.md) | In the app: treat 0 as a timeout (not tested on a device) |
| [Chrome and Electron drop up to half their frames](../../linux/x11-and-wayland/chrome-electron-drop-frames-buffer-released-late.md) | In the compositor: put the display's release fence into the dma-buf and release it at once |
| [An X11 Chromium or Electron window is frozen and takes no input after it is shown again](../../linux/x11-and-wayland/x11-electron-window-frozen-net-wm-state-hidden.md) | In the compositor: clear `_NET_WM_STATE_HIDDEN` for X11 windows too. **Workarounds for users:** focus another window, then go back |
| [Ctrl+V pastes nothing in X11 apps](../../linux/x11-and-wayland/paste-does-nothing-x11-clipboard-bridge-refuses-targets.md) | In the clipboard bridge: ignore older ownership notices (not tested on the tablet). **Workarounds for users:** copy again |

### adb and tools

| What you notice | What helps |
|---|---|
| [adb reconnects several times a second to a device behind a dead tunnel](../../android/adb-and-build-tools/adb-reconnects-endlessly-through-dead-tunnel.md) | In the tunnel: refuse connections while the far side is gone. **Workarounds for users:** run `adb disconnect <host:port>` |
| [A tool started over adb can't connect directly by UDP while a VPN or ad blocker runs](../../android/adb-and-build-tools/vpn-or-ad-blocker-catches-adb-shell-traffic.md) | In the tool: measure the public port of both ends. **Workarounds for users:** pause the VPN |

## Seen, not explained

| What was seen | Version | What is known |
|---|---|---|
| With the screen at 60 Hz, Android put a new picture on it only at every other refresh, so about half of an app's frames were lost | Android 17 (ZUXOS 2.5), 1 December 2026 | The app is told that every frame was shown. A simulated second display made no difference, and at 120 Hz nearly every refresh had a new picture. No stock Android app was tested |
| In split screen, reading a window's picture back on the GPU sometimes gives only zeros, although the window looks right on the screen | Android 16 or 17, 28 November 2026 | A reused buffer and an upside-down read were ruled out. An app can treat an all-zero read as failed and keep its last result |
| After an app update in Desk mode, ZUI opened the app's window again in a new process, without its saved state | Android 17 (ZUXOS 2.5), 9 December 2026 | Android's system UI starts `PackageUpdateActivity` in each of the app's open windows. The OPPO CPH2343 and Honor YLE-W09 closed the window instead, tested with a different window of the same app |
| Desk mode minimizes the oldest window by itself | Android 17 (ZUXOS 2.5), 27 November 2026 | ZUI's code limits each desk to 10 visible windows by default, counted over all apps. An app's nearly invisible helper window counts too |

## Not affected

- [Old frames after seeking in Chrome](../../graphics/video-codecs/chrome-old-frames-after-seeking-mediatek.md): not seen with this
  tablet's Qualcomm decoder.
- [Every window drawn on the GPU](../../android/display-and-capture/surfaceflinger-client-composition.md): in one capture the
  display hardware showed every layer, unlike on the TB336FU.
- [Taps blocked by floating Gboard](lenovo-zui-gboard-blocks-bottom-edge.md): there is no blocking strip while the
  taskbar shows. This was read from the system, not tapped.
- [Old content while a window is maximized](lenovo-zui-maximize-shows-old-content.md): ZUI refuses this kind of maximize
  here or opens a new window for it, and no gap showed.
- [A hidden second screen in PC mode](lenovo-zui-pc-mode-second-internal-display.md): this tablet's Desk mode is a different
  feature and keeps the same display.
