---
kind: device
model: LDY-AN00
---

# Honor Magic8 Pro Air (LDY-AN00): known problems and fixes

📱 Honor LDY-AN00 · Android 16, later Android 17 (MagicOS 11) · MediaTek MT6993 · Mali-G1-Ultra MC12, Arm driver r54p1

## Quirks of this device

Worst first.

| Problem | Fix |
|---|---|
| [An install or file transfer stalls because MagicOS froze the app](honor-magicos-freezes-running-app.md) | None known. **Workarounds for users:** open the app and leave it visible |
| [Linux Chrome gets lower CPU clocks than Android's Chrome](honor-chrome-clock-limits.md) | In the app: close its performance hint session, which helps a little. None known for the limits |
| [Performance hints move two compositors to slower cores](honor-ldy-an00-adpf-hints-move-threads-to-slower-cores.md) | Close the session if this repeatedly makes more frames arrive late. **Workarounds for users:** in xp, try Auto first. If scrolling stays uneven, try Off |
| [`adb install` hangs](honor-adb-install-hangs-until-confirmed.md) | None known. **Workarounds for users:** confirm two prompts on the phone. A developer option may turn them off (not tried) |
| [An APK is refused for its signature after the app was uninstalled](honor-app-twin-keeps-old-signature.md) | None known. **Workarounds for users:** run `adb uninstall <package>`, which also deletes the App Twin copy |
| [An app's own maximize button does nothing in a floating window](honor-magicos-app-maximize-button-does-nothing.md) | In the app: start a full-screen task from a service. **Workarounds for users:** press the square button in Android's title bar |
| [An activity opened from a floating window floats too](honor-magicos-task-from-floating-window-floats.md) | In the app: start it from a service. **Workarounds for users:** press the square button in Android's title bar |
| [An app can't tell PC mode, Mirror and Extend apart](honor-magicos-detect-pc-and-projection-mode.md): the PC mode setting is missing on this phone | In the app: treat a missing setting as "not PC mode" |
| [An app's log lines are missing from logcat](honor-logcat-drops-app-log-lines.md) | `adb shell setprop log.tag.<tag> V` for each tag |
| [Nothing can see the phone's 5 GHz hotspot for the first minute](honor-5-ghz-hotspot-takes-a-minute-to-appear.md) | None known. **Workarounds for users:** wait more than a minute, with the phone's Wi-Fi off |
| [An app shows 32 GB of memory on a 16 GB phone](honor-ram-shown-as-32-gb.md) | In the app: use `totalMem`, rounded up (not tested on the phone) |
| An app doesn't get `ACTION_USER_PRESENT` after unlocking if its receiver is registered with `RECEIVER_NOT_EXPORTED`. SystemUI sends it here, under its own user ID | In the app: register the receiver as exported; only the system may send this broadcast. Not checked on the phone |
| Traffic monitors count too much: `hnifb0` repeats incoming traffic, and with a VPN `tun0` repeats what `wlan0` carries | Leave both out of the total |
| An app that waits for the navigation bar to hide doesn't notice full-screen video: the bar is 0 pixels high here | In the app: if the bar takes no room, check that the status bar and the navigation bar are both hidden (tried with YouTube) |

## Also affects it

- **Graphics:** [Firefox's page goes black](../../graphics/mali/firefox-page-black-zink-render-pass-tracking.md) ·
  [old OpenGL programs draw textures in one colour](../../graphics/mali/textures-one-colour-zink-fixed-function.md) ·
  [tessellation draws nothing under Zink](../../graphics/mali/tessellation-draws-nothing-zink.md) ·
  [the GPU process crashes without Android's Vulkan loader](../../graphics/mali/gpu-process-crash-r54p1-instance-dispatch.md) ·
  [a shader picks the wrong mip level](../../graphics/mali/wrong-mip-level-negative-lod-with-bias.md) ·
  [OpenCL doesn't load in a native program](../../android/app-sandbox/opencl-library-not-accessible-for-namespace.md)
- **Display:** [Chrome scrolling at two acquire fence thresholds](../../android/display-and-capture/frames-dropped-acquire-fence-still-pending.md#choosing-between-6-and-2-ms). The cause of the skipped frames is unknown.
- **Video:** [Chrome flashes old scenes after seeking](../../graphics/video-codecs/chrome-old-frames-after-seeking-mediatek.md) ·
  [HEVC video never shows its first frame](../../android/video/hevc-no-first-frame-after-early-flush.md)
- **Power:** [a battery monitor shows 0 W](../../hardware/cpu-and-thermal/battery-power-negative-or-zero-watts.md) ·
  [which threads to put in a performance hint session (ADPF)](../../hardware/cpu-and-thermal/choose-threads-for-android-performance-hints.md) ·
  [scrolling a page of custom-drawn charts uses most of a CPU core](../../hardware/cpu-and-thermal/scrolling-custom-drawn-charts-uses-most-of-a-cpu-core.md) ·
  [its temperature limits](../../hardware/cpu-and-thermal/thermal-thresholds-differ-dumpsys-formats.md)
- **When plugged into a Linux computer:** [adb's server aborts](../../android/adb-and-build-tools/adb-server-aborts-with-libusb-usb-device.md)
- **adb and tools:** [network traffic is counted twice from `/proc/net/dev`](../../android/adb-and-build-tools/network-traffic-counted-twice-proc-net-dev.md)

## Seen, not explained

| What was seen | Version | What is known |
|---|---|---|
| [Claude Desktop shows coloured specks and blocks instead of letters](honor-ldy-an00-claude-desktop-blocks-and-specks.md) | Claude Desktop 20.3155.1 | Quit and reopen Claude. That worked once with graphics acceleration still on |
| Connected to a YLE-W09 by USB, the phone is listed but doesn't answer | Tablet on Android 16 and 17 | Live requests fail with `EPROTO`. The same phone answers a Lenovo TB522FU. More on [the tablet's page](honor-yle-w09.md#seen-not-explained) |
| The screen rests at 60 Hz when an app asks for 30 | Not recorded | It drops to 60 Hz about 0.6 s after the last frame. That is what Android reports; the panel itself wasn't measured |
| Blender's Vulkan backend doesn't start | Driver r54p1 | It needs `shaderClipDistance`, which this driver doesn't offer |
| `read -t 5` in a script run through `adb shell` once waited 11.8 seconds, and once 25 | Not recorded, 7 December | One run. Whether the screen was on wasn't recorded. A [YLE-W09](honor-yle-w09.md#seen-not-explained) was up to 2.3 seconds late |

## Not affected

- [Lines and points disappear with face culling](../../graphics/mali/lines-points-missing-face-culling.md) and
  [10-bit video codes are too high](../../graphics/mali/ten-bit-video-codes-too-high.md) on older Arm drivers.
