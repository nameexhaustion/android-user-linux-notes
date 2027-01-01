---
kind: device
model: YLE-W09
---

# Honor MagicPad 4 (YLE-W09): known problems and fixes

▤ Honor YLE-W09 · Android 16 (MagicOS 10), later Android 17 (MagicOS 11) · Snapdragon 8 Gen 5 · Adreno 829, driver 512.842

## Quirks of this device

Worst first.

**Speed and stability**

| Problem | Fix |
|---|---|
| [MagicOS freezes an app that is still in use](honor-magicos-freezes-running-app.md) | None known. **Workarounds for users:** allow the app unrestricted battery use |
| [Benchmarks and builds run at about half speed because the prime cores are parked](honor-yle-w09-parks-prime-cores.md) | In a helper run as the shell user: a repeated tap in Balanced mode. **Workarounds for users:** run it as a loop from `adb shell` |
| [The CPU is held near its lowest clocks at 41–43 °C, well below critical heat](honor-yle-w09-near-lowest-clocks-at-non-critical-heat.md) | None known. **Workarounds for users:** cool the tablet below 38 °C, or warm it to 43–44 °C, with no monitor connected |

**Windows and screen**

| Problem | Fix |
|---|---|
| [Blender's viewport, panels and timeline are black in a 10-bit window](honor-yle-w09-ten-bit-window-black.md) | In the app: use an 8-bit window. **Workarounds for users:** set `allow_rgb10_configs=false` in Mesa |
| [Resizing a floating window shows the lock screen after a display density change](honor-yle-w09-resizing-window-locks-screen.md) | None known. **Workarounds for users:** change the display size only in Settings |
| [After a density override, the dock is cut off and apps are pushed up](honor-yle-w09-density-override-clips-dock.md) | None known. **Workarounds for users:** run `adb shell wm density reset` |
| [An app's own maximize button does nothing in a floating window](honor-magicos-app-maximize-button-does-nothing.md) | In the app: start a full-screen task from a service; in PC mode, the window's own task again. **Workarounds for users:** press the square button in Android's title bar |
| [Black strips appear in a Linux window after Maximize](honor-magicos-refused-maximize-black-strips.md) | In the compositor: answer with a size of 0 × 0. **Workarounds for users:** use the square button in Android's title bar |
| [An activity opened from a floating window floats too](honor-magicos-task-from-floating-window-floats.md) | In the app: start it from a service; in PC mode, start the window's own task again. **Workarounds for users:** press the square button in Android's title bar |
| [A third floating window hides the oldest one](honor-magicos-third-floating-window-hides-oldest.md) | None known. **Workarounds for users:** open it again from the floating ball, or use PC mode |
| [A maximized see-through window has no title bar in PC mode](honor-magicos-see-through-window-no-title-bar.md) | In the app: make it opaque while maximized (not tested). **Workarounds for users:** turn transparency off |
| [The split-screen handle covers the top of an app](honor-magicos-split-screen-handle-covers-app.md) | In the app: leave the height of the status bar free |
| [A mouse pointer stays on the screen after a virtual mouse is removed](honor-yle-w09-leftover-mouse-pointer.md) | None confirmed. In the app: inject mouse events instead of creating a virtual mouse. **Workarounds for users:** connect a mouse and remove it again |
| [The fastest flick scrolls less far than Android's numbers predict](honor-magicos-lower-top-fling-speed.md) | None needed. In an app with its own glide: ask for the limit |
| [The screen runs at 60 Hz although Android accepted an app's request for 120 Hz](honor-yle-w09-refresh-rate-requests.md) | None known. **Workarounds for users:** on High, turn the app's switch on to allow higher rates or off for 60 Hz |

**Monitors and screen mirrors**

| Problem | Fix |
|---|---|
| [Connecting a monitor over USB-C to HDMI restarts Android](honor-yle-w09-monitor-restarts-android.md) | None known. **Workarounds for users:** unplug the monitor if restarts repeat. Selecting Standard before connecting worked once |
| [A USB-C monitor flashes black when a refresh rate changes or the camera opens](honor-magicos-switches-monitor-refresh-rate.md) | Partial, in the app: stop its refresh-rate requests. **Workarounds for users:** keep the camera closed |
| [A dialog or window has tiny contents on the monitor](honor-magicos-tiny-dialog-on-monitor.md) | In the app: size from the window's own density (not checked). **Workarounds for users:** open it on the tablet and move it over |
| [An app can't tell PC mode, Mirror and Extend apart](honor-magicos-detect-pc-and-projection-mode.md) | In the app: read Honor's settings |
| [A protected window turns the whole mirror black](honor-magicos-secure-window-blacks-out-mirror.md) | In the app: set `FLAG_SECURE` only while sensitive content shows. **Workarounds for users:** close the window |
| [A window disappears from a mirror while you resize it](honor-magicos-resized-window-missing-from-mirror.md) | None known. **Workarounds for users:** release it, and it returns |
| [Video on a monitor keeps its normal colours under a tint](honor-magicos-monitor-video-ignores-tint.md) | In the tool that tints: combine the picture on the GPU |
| [The first frames of a mirror have wrong colours while the screen is tinted](honor-magicos-first-captured-frames-tinted.md) | In the mirroring tool: wait 200 ms before sending |

**Keyboard and adb**

| Problem | Fix |
|---|---|
| [Ctrl+Shift+V doesn't paste with the Smart Touch Keyboard](honor-smart-touch-keyboard-drops-ctrl-shift-v.md) | None known. **Workarounds for users:** paste from the app's menu |
| [An app's log lines are missing from logcat](honor-logcat-drops-app-log-lines.md) | `adb shell setprop log.tag.<tag> V` for each tag |
| [The switch against expiring adb authorisations is missing](honor-magicos-no-switch-for-adb-authorisation-timeout.md) | None known. **Workarounds for users:** set `adb_allowed_connection_time` to 0 over adb |

**Small things for app developers**

| Problem | Fix |
|---|---|
| `Display.getRoundedCorner` reports no rounding, although the screen has round corners | Read the system property `ro.config.fillet_radius_size`. It is in dp at the panel's own density: 19 here, about 48 pixels |
| In desktop mode, an app calls `AppTask.moveToFront()` on a task that is in front already. The window opened next is then drawn under the floating windows, while Android counts it as in front | In the app: skip the call while the activity has window focus (not tried on the tablet) |
| Traffic monitors count too much: `hnifb0` repeats incoming traffic, and with a VPN `tun0` repeats what `wlan0` carries | Leave both out of the total |

**Also known:** a bug that can exhaust memory. The details are left out on purpose.

## Also affects it

- **Displays:** [a monitor stays off after heat](../../hardware/displays/monitor-stays-off-after-heat.md) ·
  [a share of the entire screen misses the extended monitor](../../android/display-and-capture/entire-screen-share-misses-extended-monitor.md) ·
  [a share turns black because of a notification](../../android/display-and-capture/screen-share-black-one-time-code-notification.md) ·
  [the wrong screen size, or a camera preview on its side](../../android/display-and-capture/screen-size-and-rotation-follow-focused-screen.md) ·
  [windows drawn on the GPU](../../android/display-and-capture/surfaceflinger-client-composition.md) ·
  [a mirroring tool misses display changes on Android 17](../../android/display-and-capture/display-listener-misses-changes-android-17.md) ·
  [a tint or overlay stays on the screen after its adb tool was killed](../../android/display-and-capture/overlay-layer-stays-after-shell-tool-was-killed.md) ·
  [a `SurfaceView` app uses 30–90 MB of graphics memory per window that nobody sees](../../android/display-and-capture/surfaceview-app-uses-extra-window-buffers.md)
- **Graphics:** [Blender's grid is missing](../../graphics/adreno/blender-grid-missing-adreno-829.md) ·
  [cull distances have no effect](../../graphics/adreno/clip-planes-ignored-standalone-clipdistance.md) ·
  [X11 Chromium apps scroll slowly](../../graphics/mesa/chromium-slow-scrolling-x11-kopper-copies.md) ·
  [Flatpak Firefox opens black](../../graphics/adreno/firefox-flatpak-black-window-sandbox-recvmsg.md) ·
  [pipelines fail when shader values share a location](../../graphics/adreno/pipeline-vk-error-unknown-packed-varyings.md) ·
  [OpenCL doesn't load in a native program](../../android/app-sandbox/opencl-library-not-accessible-for-namespace.md) ·
  [`ocl-icd` skips the OpenCL library](../../graphics/adreno/opencl-icd-qualcomm-library-skipped.md)
- **Video:** [Firefox shows black blocks](../../graphics/video-codecs/firefox-black-blocks-qualcomm-av1-minimum-size.md) ·
  [Firefox videos turn green](../../graphics/video-codecs/firefox-video-green-hardware-decoder-sessions.md) ·
  [an AV1 screen share in a call is black, other AV1 video plays](../../graphics/video-codecs/av1-screen-share-black-no-order-hints.md)
- **Sound:** [a headset's microphone moves music to call quality](../../android/audio/bluetooth-headset-microphone-moves-music-to-call-quality.md) ·
  [the microphone records silence](../../android/audio/microphone-records-silence.md) ·
  [sound drops out only on Bluetooth headphones](../../android/audio/bluetooth-sound-drops-large-aaudio-callbacks.md) ·
  [the volume keys don't change the call, or call mode ends by itself](../../android/audio/volume-keys-change-media-in-call.md) ·
  [a Discord call has no call volume](../../linux/apps/discord-call-plays-as-media-no-role.md)
- **Input and windows:** [mouse side buttons arrive as keys](../../android/windows-and-input/mouse-side-buttons-arrive-as-keys.md) ·
  [a very short tap is missed](../../android/windows-and-input/zero-length-click-is-missed.md) ·
  [the previous app flashes when a panel closes](../../android/windows-and-input/previous-app-flashes-when-panel-closes.md) ·
  [Xwayland clicks land off target](../../linux/x11-and-wayland/xwayland-clicks-land-off-target.md) ·
  [Hidden Electron app keeps using the CPU under Xwayland](../../linux/x11-and-wayland/electron-x11-app-keeps-drawing-while-hidden.md) ·
  [Xwayland copies every frame](../../linux/x11-and-wayland/xwayland-copies-frames-compositor-selection-owned.md) ·
  [Backspace stays held down and repeats](../../android/windows-and-input/backspace-stays-held-and-keeps-deleting.md) ·
  [a mouse drag lets go when the app captures the pointer](../../android/windows-and-input/drag-stops-when-app-captures-pointer.md) ·
  [an empty window appears under an app's panel in desktop mode](../../android/windows-and-input/empty-window-under-translucent-panel-desktop-mode.md) ·
  [a blurred window background turns opaque and back by itself](../../android/windows-and-input/window-blur-turns-off-when-device-is-hot.md) ·
  [an app's own pointer is hidden behind its content](../../android/windows-and-input/cursor-drawn-by-app-hidden-behind-surface-layers.md)
- **Files and USB:** [a USB drive is stuck after an app used it](../../android/storage-and-usb/usb-drive-stuck-after-app-gives-it-back.md) ·
  [small writes are slow](../../android/storage-and-usb/proxy-file-descriptors-slow-small-writes.md) ·
  [`ftruncate` fails](../../android/storage-and-usb/proxy-file-descriptors-ftruncate-enosys-vim-old-text.md) ·
  [a shared file arrives with ".bin" added](../../android/storage-and-usb/shared-file-saved-with-bin-extension.md)
- **Linux programs in an app:** [programs started over adb die](../../android/app-sandbox/programs-started-over-adb-die-with-wireless-debugging.md) ·
  [network changes go unnoticed](../../android/app-sandbox/network-change-events-never-arrive-netlink.md) ·
  ["Permission denied" from docker, sudo or sshd](../../android/app-sandbox/permission-denied-where-linux-programs-expect-unsupported.md) ·
  [the app is killed with another app's provider](../../android/app-sandbox/app-killed-when-content-provider-crashes.md) ·
  [Go programs crash](../../linux/system/go-programs-crash-under-seccomp-sigsys-handler.md) ·
  [llvmpipe crashes](../../graphics/mesa/arm64-llvmpipe-stack.md) ·
  [Electron's child programs keep memory](../../linux/apps/electron-child-processes-keep-window-buffers.md) ·
  [scanning local ports is slow](../../android/app-sandbox/port-scan-slow-bionic-connect-netd.md) ·
  [a socket's read timeout returns 0 bytes instead of an exception](../../android/app-sandbox/socket-read-timeout-returns-zero-bytes.md) ·
  ["Update available" in Claude Desktop opens ChatGPT](../../linux/apps/claude-desktop-update-available-opens-another-app.md) ·
  [Chrome 156 follows each switch between light and dark one step late](../../linux/apps/chrome-156-light-dark-switch-one-step-late.md) ·
  [installing Flatpak or GNOME Software pulls in systemd, or leaves polkit out](../../linux/system/installing-flatpak-or-polkit-pulls-in-systemd.md) ·
  [Wine or Samba needs folders that ignore upper and lower case](../../linux/file-systems/case-insensitive-folders-in-android-app-casefold.md) ·
  [`ss` and `netstat` list no ports](../../android/app-sandbox/ss-netstat-lsof-show-no-sockets.md) ·
  [`/sys/class` can't be listed](../../android/app-sandbox/sys-class-cannot-be-listed-children-readable.md) ·
  [a server can't be reached until the first unlock](../../android/app-sandbox/server-unreachable-after-restart-until-unlock.md)
- **Windows and x86 programs:** [Wine reports a noexec file system](../../android/app-sandbox/wine-noexec-filesystem-mprotect-eacces.md) ·
  [ARM64 Wine crashes in `ucrtbase`](../../linux/fex-and-wine/wine-arm64ec-crash-throwing-from-catch-block.md) ·
  [FEX apps miss a library](../../linux/fex-and-wine/fex-app-cannot-find-its-own-library-through-link.md) ·
  [FEX programs exit at start](../../linux/fex-and-wine/fex-programs-exit-at-start-fexserver-socket.md) ·
  [shaders fail with E5017 in Wine](../../linux/fex-and-wine/wine-hlsl-shaders-fail-e5017-d3dcompiler.md) ·
  [ARM64 Wine can't start 32-bit programs](../../linux/fex-and-wine/wine-arm64-32-bit-programs-kernel32-c0000135.md) ·
  [x86-64 Wine under FEX crashes with 32-bit programs](../../linux/fex-and-wine/fex-x86-wine-runs-no-32-bit-windows-programs.md) ·
  [x86-64 Wine under FEX doesn't find `kernel32.dll`](../../linux/fex-and-wine/fex-x86-wine-kernel32-not-found-drive-z.md) ·
  [Wine opens no windows on Wayland](../../linux/fex-and-wine/wine-wayland-cannot-create-window-libxkbregistry.md)
- **Power:** [a battery monitor shows 0 W](../../hardware/cpu-and-thermal/battery-power-negative-or-zero-watts.md) ·
  [its temperature limits](../../hardware/cpu-and-thermal/thermal-thresholds-differ-dumpsys-formats.md)
- **adb and tools:** [a helper started over adb doesn't notice a lost connection](../../android/adb-and-build-tools/adb-helper-keeps-running-after-disconnect.md) ·
  [connect adb to the device it runs on, after the port has changed](../../android/adb-and-build-tools/connect-adb-to-the-same-device.md) ·
  [`ln` says "Permission denied" in `/data/local/tmp`](../../android/adb-and-build-tools/ln-permission-denied-data-local-tmp.md) ·
  [network traffic is counted twice from `/proc/net/dev`](../../android/adb-and-build-tools/network-traffic-counted-twice-proc-net-dev.md) ·
  [other apps can use the adb server you run on the phone or tablet itself](../../android/adb-and-build-tools/adb-server-on-device-open-to-other-apps.md)

## Seen, not explained

| What was seen | Version | What is known |
|---|---|---|
| On 6 November the screen ran at 165 Hz with xp in front on **Medium**, just after the display manager had picked 120 Hz | Android 16, firmware 10.0.0.169 | [The rates on 19 October](honor-yle-w09-refresh-rate-requests.md#where-magicos-sets-the-limits) fit the rules found on Android 17. Those rules don't explain 165 Hz here. The tap that keeps the prime cores available was running in some tests, but pausing it for 34 s didn't change the rate |
| Blur behind a translucent terminal flashes while you type and a 1920 × 1080 monitor mirrors the tablet ([picture below](#blur-that-flashes-in-mirror-mode)). Once the monitor showed no blur, and the tablet a cropped corner of the wallpaper | Android 17 (MagicOS 11), 14 December | A cached background drops out for 40–250 ms ([Perfetto](https://perfetto.dev/docs/) layer trace). Screen recordings don't show it. It doesn't happen without the monitor. The refresh rate and the on-screen keyboard were ruled out |
| An Honor LDY-AN00 phone on the USB port stays listed but doesn't answer: 103 bytes of cached USB details can be read, and live requests fail with `EPROTO` | Android 16; again on Android 17 (MagicOS 11.0.0.108) | Another cable, tried on Android 16, didn't help. A TB522FU reaches the same phone by cable. Wireless debugging works |
| A USB stick stopped mounting after an app had driven it directly. The tablet reported that it had formatted the stick, but the old volume was still there | MagicOS, 28 November | An SM-S731B mounted the same stick. After that phone formatted it, which erases it, the stick mounted here too. Whether formatting was needed is unknown |
| Turning on Wireless debugging turned USB debugging off in Settings | Not recorded; reported again on 19 December | Only the switches were checked, not the connections |
| Sharing a 1920 × 1080 monitor in Extend mode gives a picture of another size | Android 17 (MagicOS 11), 1 December | Android drew 3605 × 2028 and the app received 1920 × 1228. What was cropped or scaled is unknown |
| The screen stays at 90 Hz with a monitor connected, although 60 Hz was asked for | MagicOS, 1 December | Tried: 60 as the lowest and highest rate in the settings, a request for a 60 Hz mode, and the user's preferred mode. Not tried without the monitor |
| With the Smart Touch Keyboard, the touchpad reports a finger (`BTN_TOUCH`) that isn't there. Once a left click came by itself | Not recorded | The click was traced to the keyboard's connection |
| With the Smart Touch Keyboard, an item under the pointer can lose its hover effect when the finger lifts off the touchpad. Native Android apps show it too | Android 17 (MagicOS 11.0.0.118), 1 January 2027 | The cause is unknown: keyboard or system. Android doesn't end the hover at every lift: in one app, 27 of 30 one-finger lifts sent no `ACTION_HOVER_EXIT` before the next touch. Whether the pointer shifts slightly at the lift wasn't checked |
| Dozens of empty tasks appear in `am stack list` but not in Recents | Android 16, 20 October | `am stack remove` reports success and removes nothing |
| One copy of an app keeps a black overlay in light mode, while a second copy of it is right | Not recorded, 20 December | Both follow the system's setting, and Android reported light mode for the black overlay too. An outdated configuration in the overlay is suspected |
| `read -t 5` in a script run through `adb shell` waits 6.7–7.3 seconds | Not recorded, 7 December | One run. Waits of 1 second kept time. Whether the screen was on wasn't recorded. An [LDY-AN00](honor-ldy-an00.md#seen-not-explained) waited far longer, an SM-S731B didn't |

### Blur that flashes in Mirror mode

![Eight frames of typing into a translucent terminal. With a mirrored monitor, the blurred background jumps to another part of the wallpaper in frames 2 and 3. Without one it stays the same.](assets/glass-blur-flash.svg)

*Illustration. The scene, the number of frames and their order are invented.*

## Not affected

- [Blender's world light is too dark](../../graphics/adreno/blender-eevee-world-light-too-dark.md) and
  [a shader picks the wrong branch](../../graphics/adreno/shader-or-not-wrong-result-512-800.md) with other Qualcomm drivers.
  Driver 512.842 gets both right on this tablet.
- [Missing 5 GHz networks](../oppo/oppo-pkm110-misses-5-ghz-networks.md): this tablet scans the channels that the
  OPPO PKM110 leaves out.
- [Gboard blocks taps at the bottom edge](../lenovo/lenovo-zui-gboard-blocks-bottom-edge.md): here Gboard's strip stays
  inside the area of the system bar.
- [Firefox black or garbled](../../graphics/adreno/firefox-black-garbled-extended-dynamic-state.md) on driver 512.762: this
  tablet has 512.842.
- Missing Landlock: it is available here ([table by device](../../android/app-sandbox/landlock-enosys-on-android-kernels.md)).
