---
kind: device
model: TB336FU
---

# Lenovo Idea Tab (TB336FU): known problems and fixes

▤ Lenovo TB336FU · Android 15 (ZUI 17) · MediaTek MT6835 · Mali-G57 MC2, driver r38p1

The chip is sold as Dimensity 6300. Some tools report it as MT8755, with `mt6835` as the platform.

## Quirks of this device

Worst first.

| Problem | What helps |
|---|---|
| [A USB stick hangs on its first write if the app that used it before crashed](lenovo-tb336fu-usb-stick-hangs-on-first-write.md) | In the app: release it cleanly, and reset the port after a crash. **Workarounds for users:** unplug the stick and plug it in again |
| [Swiping one window away in Recents ends the whole app](lenovo-zui-recents-swipe-ends-whole-app.md) | In the app: offer another way to close a window. **Workarounds for users:** close windows from the app itself |
| [Floating Gboard blocks taps along the bottom edge](lenovo-zui-gboard-blocks-bottom-edge.md) | In the app: keep controls above the bottom 96 pixels. **Workarounds for users:** close Gboard |
| [In PC mode, taps and captures go to a hidden screen](lenovo-zui-pc-mode-second-internal-display.md) | In scripts: look up the active display after every mode switch |
| [A window flashes black around its old content while it is maximized](lenovo-zui-maximize-shows-old-content.md) | In the app: report the redraw as finished only when the larger picture is ready |
| [The keyboard types nothing after you tap a window while it is being maximized](lenovo-tb336fu-tap-during-maximize-loses-keyboard-focus.md) | None known. **Workarounds for users:** wait until the window has stopped growing |
| [An app crashes with `NoSuchMethodError` for `Files.readString`](lenovo-files-readstring-nosuchmethoderror.md) | In the app: use `Files.readAllBytes` |

## Also affects it

### USB drives and files

| What you notice | What helps |
|---|---|
| [Ejecting a drive closes the app that has a file open on it](../../android/storage-and-usb/apps-killed-when-usb-drive-is-ejected.md) | Close the files before you eject |
| [Deleting an "empty" folder also deletes a file that was just saved there](../../android/storage-and-usb/saf-delete-directory-removes-new-files.md) | In the app: don't delete folders through this interface |
| [Eject hangs after an app has used the drive directly](../../android/storage-and-usb/usb-drive-stuck-after-app-gives-it-back.md) | Unplug the stick and plug it in again |
| [Android takes a USB drive back as soon as an app lets go of it](../../android/storage-and-usb/android-remounts-usb-drive-after-releaseinterface.md) | In the app: close the connection without `releaseInterface()` |
| [A USB drive has no folder under `/storage`](../../android/storage-and-usb/usb-drive-has-no-public-path.md) | Open it through Android's file picker |
| [Saving makes a second file called "name (1)"](../../android/storage-and-usb/saf-rename-or-create-makes-name-1-copy.md) | Rename it by hand. In the app: check the name you get back |
| [Old text stays at the end of a file saved with `vim`](../../android/storage-and-usb/proxy-file-descriptors-ftruncate-enosys-vim-old-text.md) | Save to a new file |
| [Programs that write in small pieces are very slow](../../android/storage-and-usb/proxy-file-descriptors-slow-small-writes.md) | Write in pieces of 128 KiB |

### Screen sharing and video

| What you notice | What helps |
|---|---|
| [Screen mirroring stays black](../../graphics/video-codecs/hevc-encoder-no-memory-at-high-refresh-rate.md) | Choose a smaller size or a lower frame rate |
| [Text in a shared screen stays blurry after a window closes](../../graphics/video-codecs/mediatek-hevc-blur.md) | In the app: request a key frame during the change |
| [H.264 video is black in Chrome](../../graphics/video-codecs/chrome-black-video-mediatek-h264-overlay.md) | In the decoder's client: don't ask for overlay output |
| [A Discord stream shows frames out of order](../../linux/apps/discord-live-stream-frames-out-of-order.md) | In the VA-API driver: wait for the frame when it is drawn. **Workarounds for users:** turn off hardware decoding (not tested) |
| [A mirrored screen stays at 60 Hz](../../hardware/displays/mirrored-screen-stuck-at-60-hz.md) | In the mirroring tool, on Android 14 or later: ask for the panel's highest rate |
| [Android draws every window on the GPU, the stock launcher's too](../../android/display-and-capture/surfaceflinger-client-composition.md) | None. It is normal on this tablet |
| [A `SurfaceView` app uses 30–90 MB of graphics memory per window that nobody sees](../../android/display-and-capture/surfaceview-app-uses-extra-window-buffers.md) | In the app: take the window's surface with `takeSurface()` |
| [The backlight stays on when a tool blacks out the tablet's own screen](../../android/display-and-capture/turn-tablet-screen-off-while-it-keeps-running.md) | On Android 15 and later: `cmd display power-off` |
| [VP9 with three spatial layers (L3T3_KEY) doesn't decode](../../graphics/video-codecs/mediatek-vp9-spatial-layers-decoder-error.md) | None known. In the app: decode in software when it fails (not tried) |
| [A mirrored screen stays blurry until something moves](../../android/video/remote-screen-stays-blurry-key-frame-never-comes.md) | In the tool: restart the stream if no key frame comes within 250 ms. **Workarounds for users:** move something on the mirrored screen |
| [The microphone has short gaps in calls on a MediaTek tablet](../../android/audio/microphone-gaps-callbacks-in-pairs.md) | In the app: size the buffer by the longest wait between callbacks |

### Graphics

| What you notice | What helps |
|---|---|
| [OpenGL programs can't use Zink with Mesa 26.2](../../graphics/mesa/zink-26-2-needs-maintenance5.md) | Stay on a Mesa version before 26.2 |
| [OpenGL runs on the CPU, because Zink needs `nullDescriptor`](../../graphics/mali/zink-software-rendering-no-null-descriptor.md) | In a driver layer: stand in for the feature, which Mesa requires on purpose |
| [Old OpenGL programs draw textures in one colour](../../graphics/mali/textures-one-colour-zink-fixed-function.md) | Software rendering, or a change in a layer above the driver |
| [Black and transparent white are swapped in an old texture format](../../graphics/mesa/luminance4-alpha4-swapped.md) | In Zink: treat the format as unsupported |
| [OpenGL ES draws black after a uniform lookup without a context](../../android/display-and-capture/gl-black-uniform-location-without-context.md) | In the app: look it up while the context is current |
| [OpenCL doesn't load in a native program](../../android/app-sandbox/opencl-library-not-accessible-for-namespace.md) | In the program: load it with `android_load_sphal_library()` |

### Linux programs

| What you notice | What helps |
|---|---|
| [Linux programs stop with "Permission denied" over something optional](../../android/app-sandbox/permission-denied-where-linux-programs-expect-unsupported.md) | In the app that hosts them: change the error it returns |
| [Linux programs die with "Bad system call"](../../android/app-sandbox/programs-die-with-sigsys-bad-system-call.md) | In the app that hosts them: catch SIGSYS and return `ENOSYS` |
| [systemd kills `journald` or `logind` after the app was in the background](../../android/app-sandbox/systemd-watchdog-timeout-after-app-was-frozen.md) | Turn off systemd's service watchdogs |
| [Chrome opens the front camera although a site asks for the rear one](../../linux/apps/chrome-opens-wrong-camera.md) | Put the camera you want first in Chrome's camera settings |
| [Programs keep running after a terminal tab closes](../../linux/system/closing-terminal-leaves-programs-running-blocked-read.md) | In the terminal app: wake the thread that reads the terminal before you count on the hang-up |
| [SSH stops with "Connection timed out during banner exchange"](../../linux/system/ssh-times-out-during-banner-exchange-ipqos-ef.md) | On the server: set `IPQoS cs0` |
| [A Flatpak app's window has only a close button](../../linux/x11-and-wayland/gtk-flatpak-window-only-close-button.md) | In the script or launcher: set `DBUS_SESSION_BUS_ADDRESS` |
| [`ss` and `netstat` list no ports](../../android/app-sandbox/ss-netstat-lsof-show-no-sockets.md) | Run `netstat` over adb |
| [Landlock is missing](../../android/app-sandbox/landlock-enosys-on-android-kernels.md) | In the program: ask the kernel at run time |

### adb and tools

| What you notice | What helps |
|---|---|
| [A helper started over adb doesn't notice a lost connection](../../android/adb-and-build-tools/adb-helper-keeps-running-after-disconnect.md) | In the tool: an `exec:` stream as its input, and pings |
| [`ln` says "Permission denied" in `/data/local/tmp`](../../android/adb-and-build-tools/ln-permission-denied-data-local-tmp.md) | In the script: use `mkdir` for the lock |

### Display and performance

| What you notice | What helps |
|---|---|
| [A few blinking dots keep a CPU core busy and make an app stutter](../../hardware/cpu-and-thermal/blinking-view-animation-keeps-cpu-core-busy.md) | In the app: change all of them from one 10 Hz timer, and stop it off screen |
| [Opening or updating a short list takes a third of a second (nested `LinearLayout`s)](../../hardware/cpu-and-thermal/nested-linearlayout-measures-rows-many-times.md) | In the app: `setBaselineAligned(false)`, and an exact size for the root |

### Windows and input

| What you notice | What helps |
|---|---|
| [Space keeps repeating after a language switch in Gboard](../../android/windows-and-input/gboard-space-repeats-after-language-switch.md) | In the app: save an early release until the press arrives. **Workarounds for users:** leave the screen keyboard open when switching languages |
| [Gboard deletes the wrong text or repeats a word after you move the cursor](../../android/windows-and-input/gboard-corrects-wrong-word-after-caret-moves.md) | In the app: limit corrections to text typed there and reset an interrupted composition |
| [On-screen typing stalls until you press a physical key](../../android/windows-and-input/on-screen-typing-stalls-until-physical-key.md) | In the app: return `true` from `beginBatchEdit` when you start a batch |
| [Clicks from a virtual mouse or a touchpad tap do nothing in one app](../../android/windows-and-input/clicks-do-nothing-without-button-press-event.md) | In the app: take clicks without `ACTION_BUTTON_PRESS` (not tested on a device). **Workarounds for users:** use a real mouse |
| [An overlay stays under the soft keyboard while the app's window floats](../../android/windows-and-input/keyboard-covers-overlay-no-ime-inset-below-floating-window.md) | In the app: read the keyboard inset from a screen-sized context (position not checked) |
| [After `recreate()`, an edge-to-edge app is padded by the system bars again](../../android/windows-and-input/recreate-brings-back-system-bar-padding-android-15.md) | In the app: let the content root pass the insets on |
| [Overlays vanish while a Play Protect dialog is open](../../android/windows-and-input/overlays-disappear-while-play-protect-dialog-is-open.md) | Answer the dialog |

## Seen, not explained

| What was seen | Version | What is known |
|---|---|---|
| Writing 512 MiB files to a USB stick through Android's file picker slows down by the third: 28.8, 26.0, then 6.9 MiB/s, final flush included | Android 15 (ZUI 17), 28 November 2026 | Unplugging the stick and plugging it in again gave the same: 28.9, 25.6, then 7.0 MiB/s. Reads stayed at 40.8 MiB/s. The stick itself is suspected, not shown |
| Outside PC mode, floating windows stay above every full-screen app, even one opened later | Android 15 (ZUI 17) | Only an app overlay appeared above them |

## Not affected

- [Window blur that isn't drawn](lenovo-zui-window-blur-not-drawn.md): this tablet does blur what is behind a
  translucent terminal, unlike the TB710FU.
- [A transparent caption that turns black](../../android/windows-and-input/transparent-caption-turns-black.md):
  the app's own colour filled the strip here.
- [An app's own full-screen button that does nothing](lenovo-zui-refuses-full-screen-from-floating-window.md): ZUI on Android 15
  grants the request.
