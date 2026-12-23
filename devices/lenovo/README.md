[Field guide](../../README.md) / [Devices](../README.md)

# Lenovo

Lenovo's version of Android is called ZUI, and ZUXOS in newer releases. Each model page also lists the problems from the rest
of this guide that affect the tablet.

| Name | Model | Chip | GPU and driver | Tested with |
|---|---|---|---|---|
| ▤ Idea Tab | [TB336FU](lenovo-tb336fu.md) | MediaTek MT6835 (Dimensity 6300) | Mali-G57 MC2, Arm r38p1 | Android 15 (ZUI 17) |
| ▤ Legion Y900 13 | [TB522FU](lenovo-tb522fu.md) | Snapdragon 8 Elite | Adreno 830, Qualcomm 512.800.76 | Android 16 (ZUXOS 2.0), Android 17 (ZUXOS 2.5) |
| ▤ Xiaoxin Pad Pro GT 11.1 | [TB710FU](lenovo-tb710fu.md) | Snapdragon 8 Gen 3 | Adreno 750, Qualcomm 512.762.37 | Android 16 (ZUXOS 1.5) |

The model after each line is where the problem was seen. Other Lenovo tablets may have it too.

## Windows close, or apps restart

- [Android restarts after a two-finger touch while a monitor is connected](lenovo-tb522fu-two-finger-touch-restarts-android.md) · TB522FU
- [The system interface restarts when an app shows a BGRA buffer](lenovo-tb710fu-bgra-buffer-restarts-system-ui.md) · TB710FU
- [Swiping one window away in Recents ends the whole app](lenovo-zui-recents-swipe-ends-whole-app.md) · all three models
- [In Desk mode, closing an app's last window on one screen, or unplugging the monitor, ends the whole app](lenovo-zui-desk-mode-closing-last-window-ends-app.md) · TB522FU
- [Tapping an app's icon on the other screen restarts the app](lenovo-zui-icon-on-other-screen-restarts-app.md) · TB522FU
- [Opening an app on the tablet closes its windows on the monitor](lenovo-zui-opening-app-closes-its-monitor-windows.md) · TB522FU
- [A stopped app doesn't answer when another app asks for its data](lenovo-zui-blocks-background-start-of-stopped-app.md) · TB522FU, TB710FU
- [An app crashes with `NoSuchMethodError` for `Files.readString`](lenovo-files-readstring-nosuchmethoderror.md) · TB336FU

## Windows open in the wrong place or size

- [Every floating window opens at the same tall size](lenovo-zui-floating-window-ignores-requested-size.md) · TB522FU
- [Windows opened while Desk mode starts, or a monitor is plugged in, get the wrong size and come to the front](lenovo-zui-windows-opened-during-desk-mode-switch-misplaced.md) · TB522FU
- [A window that resizes itself keeps its old frame and shadow in Desk mode](lenovo-zui-resized-window-keeps-old-frame.md) · TB522FU
- [A split-screen app opens on top of the other one while a monitor shows a window](lenovo-zui-split-screen-opens-on-same-side.md) · TB522FU
- [Split screen can't show two windows of one app](lenovo-zui-split-screen-second-window-of-same-app.md) · TB710FU
- [An app's own full-screen button does nothing in a floating window](lenovo-zui-refuses-full-screen-from-floating-window.md) · TB522FU
- [The Recents key opens Recents on the monitor](lenovo-zui-recents-key-opens-on-monitor.md) · TB522FU
- [The status bar and taskbar stay on top of a full-screen overlay in Desk mode](lenovo-zui-desk-bars-stay-over-full-screen-overlay.md) · TB522FU
- [An app is told the wrong state or position for its maximized window in Desk mode](lenovo-zui-desk-mode-reports-maximized-window-wrongly.md) · TB522FU

## The picture looks wrong

- [Full-screen HDR video turns the screen grey, or half bright and half grey](lenovo-tb710fu-fullscreen-hdr-video-grey.md) · TB710FU
- [An ordinary page looks dimmed in an HDR-capable app, and flashes when menus open](lenovo-tb710fu-dims-hdr-capable-windows.md) · TB710FU
- [Dragging a window turns the desktop around it black](lenovo-zui-dragging-window-turns-desktop-black.md) · TB522FU
- [A window flashes black around its old content while it is maximized](lenovo-zui-maximize-shows-old-content.md) · TB336FU
- [A see-through floating window shows flat grey behind it](lenovo-zui-translucent-floating-window-shows-grey.md) · TB522FU, TB710FU
- [The wallpaper stays dark behind a see-through app after Desk mode](lenovo-zui-wallpaper-dark-behind-translucent-window.md) · TB522FU
- [The wallpaper stays sharp behind a window that asks for blur](lenovo-zui-window-blur-not-drawn.md) · TB710FU
- [Terminal text has stretched i and l and squeezed m](lenovo-zui-monospace-text-proportional.md) · TB710FU

## Taps, keys and the touchpad

- [Floating Gboard blocks taps along the bottom edge](lenovo-zui-gboard-blocks-bottom-edge.md) · TB336FU
- [The keyboard types nothing after you tap a window while it is being maximized](lenovo-tb336fu-tap-during-maximize-loses-keyboard-focus.md) · TB336FU
- [In PC mode, taps and captures go to a hidden screen](lenovo-zui-pc-mode-second-internal-display.md) · TB336FU
- [The Esc key acts as Back](lenovo-zui-escape-acts-as-back.md) · TB522FU
- [The touchpad does nothing in games with mouse look](lenovo-zui-touchpad-no-events-pointer-capture.md) · TB710FU

## Speed, sensors and USB

- [A USB stick hangs on its first write if the app that used it before crashed](lenovo-tb336fu-usb-stick-hangs-on-first-write.md) · TB336FU
- [The launcher keeps one CPU core busy in Desk mode](lenovo-zui-launcher-uses-full-cpu-core-in-desk-mode.md) · TB522FU
- [ZUI undoes a refresh-rate limit set with adb](lenovo-zui-refresh-rate-setting-changes-by-itself.md) · TB522FU, TB710FU
- [The proximity sensor reports "near" by itself at unlock](lenovo-tb522fu-proximity-near-at-unlock.md) · TB522FU
- [The battery's voltage sensor reports "Shutdown" on a healthy tablet](lenovo-tb522fu-battery-voltage-sensor-reports-shutdown.md) · TB522FU

## Seen on ZUI, model not recorded

- While you drag a floating window, ZUI doesn't update the insets it reports to the app. Space that the app had left free for a
  bar can stay black until you let go. In the app: draw over that space during the drag, and resize at its end.
- ZUI's camera permission dialog closes after 10 seconds without an answer, and the app gets no access.
- ZUI's Recents doesn't show the name and icon that an app sets for one of its windows with `TaskDescription`.
