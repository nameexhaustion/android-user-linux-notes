[Field guide](../README.md)

# Browse by source

Find the field notes that cite each source.

## Other findings

### android.googlesource.com

- [adb protocol](<https://android.googlesource.com/platform/packages/modules/adb/+/refs/heads/main/docs/dev/protocol.md>) · [Connect adb to the device it runs on, after the port has changed](<../android/adb-and-build-tools/connect-adb-to-the-same-device.md>)
- [AdbDebuggingManager](<https://android.googlesource.com/platform/frameworks/base/+/refs/heads/android16-release/services/core/java/com/android/server/adb/AdbDebuggingManager.java>) · [MagicOS has no "Disable adb authorisation timeout", so Android can ask again about a computer you always allowed](<../devices/honor/honor-magicos-no-switch-for-adb-authorisation-timeout.md>)
- [additions for all processes](<https://android.googlesource.com/platform/bionic/+/refs/heads/main/libc/SECCOMP_ALLOWLIST_COMMON.TXT>) · [Linux programs die with SIGSYS ("Bad system call") in an Android app: openat2, accept, clone3 and others](<../android/app-sandbox/programs-die-with-sigsys-bad-system-call.md>)
- [Android 16's backup agent manager](<https://android.googlesource.com/platform/frameworks/base/+/refs/tags/android-16.0.0_r1/services/backup/java/com/android/server/backup/BackupAgentConnectionManager.java#196>) · [Dozens of unrelated Android apps are killed within seconds overnight, foreground services included](<../android/app-sandbox/apps-killed-overnight-during-backup.md>)
- [Android's C library](<https://android.googlesource.com/platform/bionic/+/refs/tags/android-16.0.0_r1/libc/bionic/grp_pwd.cpp#553>) · [An embedded PipeWire server crashes when the next client connects](<../linux/system/pipewire-startup-thread.md>)
- [Android's display settings](<https://android.googlesource.com/platform/frameworks/base/+/android17-release/core/res/res/values/config.xml#6052>) · [The Honor MagicPad 4 (YLE-W09) ignores an app's refresh rate request](<../devices/honor/honor-yle-w09-refresh-rate-requests.md>)
- [Android's logging library](<https://android.googlesource.com/platform/system/logging/+/refs/heads/android16-release/liblog/properties.cpp>) · [An app's log lines never appear in logcat on Honor's MagicOS](<../devices/honor/honor-logcat-drops-app-log-lines.md>)
- [Android's main branch](<https://android.googlesource.com/platform/frameworks/av/+/refs/heads/main/media/ndk/NdkImageReader.cpp>) · [An app aborts in fdsan after AImageReader_acquireLatestImageAsync returned a fence](<../android/video/fdsan-abort-aimagereader-acquirelatestimageasync.md>)
- [Android's screen recorder](<https://android.googlesource.com/platform/frameworks/av/+/refs/heads/main/cmds/screenrecord/screenrecord.cpp>) · [A window disappears from scrcpy and other screen mirrors while you resize it on MagicOS](<../devices/honor/honor-magicos-resized-window-missing-from-mirror.md>)
- [Android's Scroller.java](<https://android.googlesource.com/platform/frameworks/base/+/refs/heads/main/core/java/android/widget/Scroller.java>) · [Flicking again and again doesn't scroll faster in an app, although it does in Chrome](<../android/windows-and-input/repeated-flicks-do-not-speed-up-scrolling.md>)
- [android-15.0.0_r1](<https://android.googlesource.com/platform/frameworks/base/+/refs/tags/android-15.0.0_r1/core/java/com/android/internal/policy/PhoneWindow.java>) · [After recreate(), an edge-to-edge app is padded by the system bars again (first Android 15 release)](<../android/windows-and-input/recreate-brings-back-system-bar-padding-android-15.md>)
- [android-15.0.0_r2](<https://android.googlesource.com/platform/frameworks/base/+/refs/tags/android-15.0.0_r2/core/java/com/android/internal/policy/PhoneWindow.java>) · [After recreate(), an edge-to-edge app is padded by the system bars again (first Android 15 release)](<../android/windows-and-input/recreate-brings-back-system-bar-padding-android-15.md>)
- [android15-6.6](<https://android.googlesource.com/kernel/common/+/refs/heads/android15-6.6/arch/arm64/configs/gki_defconfig>) · [Landlock is missing on most Android devices (landlock_create_ruleset: ENOSYS), even with Android 17](<../android/app-sandbox/landlock-enosys-on-android-kernels.md>)
- [android16-6.12](<https://android.googlesource.com/kernel/common/+/refs/heads/android16-6.12/arch/arm64/configs/gki_defconfig>) · [Landlock is missing on most Android devices (landlock_create_ruleset: ENOSYS), even with Android 17](<../android/app-sandbox/landlock-enosys-on-android-kernels.md>)
- [appdomain_tmpfs in te_macros](<https://android.googlesource.com/platform/system/sepolicy/+/refs/heads/main/public/te_macros>) · [Firefox's content processes crash in a loop in an Android app: reopening a memfd returns EACCES](<../android/app-sandbox/firefox-tabs-crash-memfd-reopen-eacces.md>)
- [AudioService.java](<https://android.googlesource.com/platform/frameworks/base/+/refs/heads/main/services/core/java/com/android/server/audio/AudioService.java>) · [The volume keys don't change the call, or Android leaves call mode by itself](<../android/audio/volume-keys-change-media-in-call.md>)
- [calls blocked for apps](<https://android.googlesource.com/platform/bionic/+/refs/heads/main/libc/SECCOMP_BLOCKLIST_APP.TXT>) · [Linux programs die with SIGSYS ("Bad system call") in an Android app: openat2, accept, clone3 and others](<../android/app-sandbox/programs-die-with-sigsys-bad-system-call.md>)
- [calls of its C library](<https://android.googlesource.com/platform/bionic/+/refs/heads/main/libc/SYSCALLS.TXT>) · [Linux programs die with SIGSYS ("Bad system call") in an Android app: openat2, accept, clone3 and others](<../android/app-sandbox/programs-die-with-sigsys-bad-system-call.md>)
- [CCodecBufferChannel.cpp](<https://android.googlesource.com/platform/frameworks/av/+/refs/heads/main/media/codec2/sfplugin/CCodecBufferChannel.cpp>) · [MediaCodec keeps too few input buffers when the NDK is used without callbacks](<../android/video/mediacodec-input-buffers-fixed-synchronous-ndk.md>)
- [clears the flag when there is no source activity](<https://android.googlesource.com/platform/frameworks/base/+/android-15.0.0_r1/services/core/java/com/android/server/wm/ActivityStarter.java#2723>) · [Lenovo's ZUI opens a split-screen app on top of the other one while a monitor shows a window](<../devices/lenovo/lenovo-zui-split-screen-opens-on-same-side.md>)
- [ContentProviderHelper.java](<https://android.googlesource.com/platform/frameworks/base/+/refs/heads/main/services/core/java/com/android/server/am/ContentProviderHelper.java>) · [An Android app is killed with "DEPENDENCY DIED" when another app's ContentProvider crashes](<../android/app-sandbox/app-killed-when-content-provider-crashes.md>)
- [CursorInputMapper.cpp](<https://android.googlesource.com/platform/frameworks/native/+/refs/heads/android16-release/services/inputflinger/reader/mapper/CursorInputMapper.cpp>) · [A mouse's Back and Forward buttons do nothing because Android sends them as keys](<../android/windows-and-input/mouse-side-buttons-arrive-as-keys.md>)
- [DesktopModeCompatPolicy](<https://android.googlesource.com/platform/frameworks/base/+/refs/heads/android16-qpr2-release/core/java/com/android/internal/policy/DesktopModeCompatPolicy.java>) · [A window jumps to another place in DeX when its app brings it to the front](<../android/windows-and-input/window-jumps-when-app-raises-it-desktop-mode.md>)
- [Display.java](<https://android.googlesource.com/platform/frameworks/base/+/refs/heads/android16-release/core/java/android/view/Display.java>) · [Camera preview is a quarter turn out, or an app gets the wrong screen size, while a monitor has focus](<../android/display-and-capture/screen-size-and-rotation-follow-focused-screen.md>)
- [egl.cpp](<https://android.googlesource.com/platform/frameworks/native/+/main/opengl/libs/EGL/egl.cpp>) · [OpenGL ES draws black without an error because a uniform's location was looked up without a context](<../android/display-and-capture/gl-black-uniform-location-without-context.md>)
- [Engine.cpp](<https://android.googlesource.com/platform/frameworks/av/+/refs/heads/main/services/audiopolicy/enginedefault/src/Engine.cpp>) · [Music drops to call quality when an app uses a Bluetooth headset's microphone](<../android/audio/bluetooth-headset-microphone-moves-music-to-call-quality.md>) · [Videos go silent when you join a call with a monitor connected](<../android/audio/video-silent-during-call-with-monitor.md>)
- [ExternalDisplayPolicy](<https://android.googlesource.com/platform/frameworks/base/+/refs/tags/android-16.0.0_r1/services/core/java/com/android/server/display/ExternalDisplayPolicy.java>) · [External monitor turns off when an Android tablet gets hot and stays off after it cools](<../hardware/displays/monitor-stays-off-after-heat.md>)
- [FileInputStream.read in Android's libcore](<https://android.googlesource.com/platform/libcore/+/0fb6f4a6a15791c27ce794f44d09f6e92232f7f9/ojluni/src/main/java/java/io/FileInputStream.java#252>) · [Socket read timeout returns 0 bytes instead of an exception on Android](<../android/app-sandbox/socket-read-timeout-returns-zero-bytes.md>)
- [FileSystemProvider.java](<https://android.googlesource.com/platform/frameworks/base/+/refs/heads/main/core/java/com/android/internal/content/FileSystemProvider.java>) · [renameDocument or createDocument makes "name (1)" instead of replacing the file or failing](<../android/storage-and-usb/saf-rename-or-create-makes-name-1-copy.md>) · [Deleting an "empty" folder with deleteDocument can delete files that were just added to it](<../android/storage-and-usb/saf-delete-directory-removes-new-files.md>)
- [framework's](<https://android.googlesource.com/platform/frameworks/base/+/refs/heads/main/core/java/android/os/FileUtils.java>) · [A shared file arrives with ".bin" added to its name](<../android/storage-and-usb/shared-file-saved-with-bin-extension.md>)
- [FuseBridgeLoop.cc](<https://android.googlesource.com/platform/system/core/+/refs/heads/main/libappfuse/FuseBridgeLoop.cc>) · [ftruncate fails with ENOSYS on openProxyFileDescriptor files, and vim can leave old text at the end](<../android/storage-and-usb/proxy-file-descriptors-ftruncate-enosys-vim-old-text.md>)
- [GestureConverter.cpp](<https://android.googlesource.com/platform/frameworks/native/+/refs/heads/android16-release/services/inputflinger/reader/mapper/gestures/GestureConverter.cpp>) · [A two-finger touchpad swipe selects text instead of scrolling](<../android/windows-and-input/two-finger-swipe-selects-text.md>)
- [Google's Pixel 4 XL (coral)](<https://android.googlesource.com/device/google/coral/+/f9283b3aef2d558a8a43b7dc1b7f17cd173976b9/coral/overlay/frameworks/base/core/res/res/values/config.xml#196>) · [The Honor MagicPad 4 (YLE-W09) ignores an app's refresh rate request](<../devices/honor/honor-yle-w09-refresh-rate-requests.md>)
- [GraphicBufferSource](<https://android.googlesource.com/platform/frameworks/av/+/android-15.0.0_r1/media/module/bqhelper/GraphicBufferSource.cpp#769>) · [Shared screen stays blurry after a window closes or a page scrolls on MediaTek's HEVC encoder](<../graphics/video-codecs/mediatek-hevc-blur.md>)
- [InputDispatcher.cpp](<https://android.googlesource.com/platform/frameworks/native/+/refs/heads/android16-release/services/inputflinger/dispatcher/InputDispatcher.cpp>) · [A menu flashes open and closes when clicked with a real mouse](<../android/windows-and-input/menu-closes-on-mouse-click-hover-exit.md>)
- [IoBridge.read in Android 15](<https://android.googlesource.com/platform/prebuilts/fullsdk/sources/+/refs/heads/androidx-constraintlayout-release/android-35/libcore/io/IoBridge.java#603>) · [Socket read timeout returns 0 bytes instead of an exception on Android](<../android/app-sandbox/socket-read-timeout-returns-zero-bytes.md>)
- [KillProcessesUsingPath](<https://android.googlesource.com/platform/system/vold/+/refs/heads/main/Utils.cpp>) · [Ejecting a USB drive or SD card kills the Android app that has a file open on it, with SIGINT](<../android/storage-and-usb/apps-killed-when-usb-drive-is-ejected.md>)
- [list of terminal ioctls for apps](<https://android.googlesource.com/platform/system/sepolicy/+/refs/heads/main/public/ioctl_macros>) · [Terminal programs don't recognise their terminal with glibc 2.42 or later: ioctl TCGETS2 is refused](<../android/app-sandbox/terminal-programs-fail-glibc-2-42-tcgets2.md>)
- [MediaProvider's FileUtils.java](<https://android.googlesource.com/platform/packages/providers/MediaProvider/+/refs/heads/main/src/com/android/providers/media/util/FileUtils.java>) · [A shared file arrives with ".bin" added to its name](<../android/storage-and-usb/shared-file-saved-with-bin-extension.md>)
- [MemoryLimiter.java](<https://android.googlesource.com/platform/frameworks/base/+/android17-release/services/core/java/com/android/server/am/MemoryLimiter.java>) · [Android 17 kills an app together with every program it started ("MemoryLimiter:AnonSwap")](<../android/app-sandbox/app-and-child-processes-killed-memory-limiter-android-17.md>)
- [mime.types](<https://android.googlesource.com/platform/external/mime-support/+/refs/heads/main/mime.types>) · [A shared file arrives with ".bin" added to its name](<../android/storage-and-usb/shared-file-saved-with-bin-extension.md>)
- [NdkMediaCodec.cpp](<https://android.googlesource.com/platform/frameworks/av/+/refs/heads/main/media/ndk/NdkMediaCodec.cpp>) · [MediaCodec keeps too few input buffers when the NDK is used without callbacks](<../android/video/mediacodec-input-buffers-fixed-synchronous-ndk.md>)
- [OverScroller.java](<https://android.googlesource.com/platform/frameworks/base/+/refs/heads/main/core/java/android/widget/OverScroller.java>) · [Flicking again and again doesn't scroll faster in an app, although it does in Chrome](<../android/windows-and-input/repeated-flicks-do-not-speed-up-scrolling.md>)
- [PhantomProcessList.java](<https://android.googlesource.com/platform/frameworks/base/+/refs/heads/main/services/core/java/com/android/server/am/PhantomProcessList.java>) · [Programs started by an Android app keep the CPU cores the app had when it started them](<../hardware/cpu-and-thermal/build-keeps-cores-it-started-with-cpuset.md>)
- [PointerChoreographer.cpp](<https://android.googlesource.com/platform/frameworks/native/+/refs/heads/main/services/inputflinger/PointerChoreographer.cpp>) · [Remote control clicks land on the monitor, or no mouse pointer shows there](<../android/windows-and-input/remote-mouse-clicks-go-to-monitor.md>)
- [PublicVolume.cpp](<https://android.googlesource.com/platform/system/vold/+/refs/heads/main/model/PublicVolume.cpp>) · [Ejecting a USB drive or SD card kills the Android app that has a file open on it, with SIGINT](<../android/storage-and-usb/apps-killed-when-usb-drive-is-ejected.md>)
- [RefreshRateSelector.cpp](<https://android.googlesource.com/platform/frameworks/native/+/refs/heads/android16-release/services/surfaceflinger/Scheduler/RefreshRateSelector.cpp>) · [One window's 60 Hz request drops the whole app to 48 fps on a 144 Hz panel](<../hardware/displays/frame-rate-request-slows-whole-app.md>)
- [release_interface](<https://android.googlesource.com/platform/frameworks/base/+/refs/heads/main/core/jni/android_hardware_UsbDeviceConnection.cpp>) · [Android takes a USB drive back as soon as an app calls releaseInterface(), and the next claim fails](<../android/storage-and-usb/android-remounts-usb-drive-after-releaseinterface.md>)
- [SensitiveContentProtectionManagerService](<https://android.googlesource.com/platform/frameworks/base/+/refs/heads/android16-release/services/core/java/com/android/server/SensitiveContentProtectionManagerService.java>) · [Screen share turns black with "App content hidden from screen share for security"](<../android/display-and-capture/screen-share-black-one-time-code-notification.md>)
- [service source](<https://android.googlesource.com/platform/frameworks/base/+/refs/heads/main/services/core/java/com/android/server/media/projection/MediaProjectionManagerService.java>) · [Sharing the entire screen shows the tablet instead of the extended monitor](<../android/display-and-capture/entire-screen-share-misses-extended-monitor.md>)
- [service.cpp](<https://android.googlesource.com/platform/system/core/+/refs/heads/main/init/service.cpp>) · [Programs started over adb die when Wireless debugging turns off, even with setsid or nohup](<../android/app-sandbox/programs-started-over-adb-die-with-wireless-debugging.md>)
- [Settings.java](<https://android.googlesource.com/platform/frameworks/base/+/refs/heads/android16-release/core/java/android/provider/Settings.java>) · [App crashes with SecurityException when it reads mouse_reverse_vertical_scrolling on Android 16](<../android/windows-and-input/securityexception-reading-mouse-settings-android-16.md>)
- [StorageManagerService](<https://android.googlesource.com/platform/frameworks/base/+/refs/heads/android15-release/services/core/java/com/android/server/StorageManagerService.java>) · [USB stick is missing under /storage although Android has mounted it](<../android/storage-and-usb/usb-drive-has-no-public-path.md>)
- [surface_control.h](<https://android.googlesource.com/platform/frameworks/native/+/main/include/android/surface_control.h>) · [A Vulkan program in MAILBOX mode runs at a tenth of its speed when its buffers go straight to SurfaceFlinger](<../android/display-and-capture/vulkan-mailbox-ten-times-slower-buffers-return-late.md>)
- [upstream does](<https://android.googlesource.com/platform/packages/modules/adb/+/ce2026f6%5E%21/>) · [adb's server aborts when a USB phone is plugged in and ADB_LIBUSB=1 is set](<../android/adb-and-build-tools/adb-server-aborts-with-libusb-usb-device.md>)
- [VelocityTracker.cpp](<https://android.googlesource.com/platform/frameworks/native/+/refs/heads/main/libs/input/VelocityTracker.cpp>) · [A swipe sent to another program or device scrolls unevenly or stops without a fling](<../android/windows-and-input/forwarded-swipe-scrolls-unevenly-or-does-not-fling.md>)
- [VirtualDisplayAdapter](<https://android.googlesource.com/platform/frameworks/base/+/refs/heads/android16-release/services/core/java/com/android/server/display/VirtualDisplayAdapter.java>) · [A mirrored Android screen runs at 60 Hz on a 90, 120 or 144 Hz panel](<../hardware/displays/mirrored-screen-stuck-at-60-hz.md>)
- [Visibility.onDisappear](<https://android.googlesource.com/platform/frameworks/base/+/refs/tags/android-16.0.0_r1/core/java/android/transition/Visibility.java>) · [A view set to GONE stays visible after a Fade transition is cut short](<../android/windows-and-input/view-stays-visible-after-interrupted-fade.md>)
- [Vulkan's loader](<https://android.googlesource.com/platform/frameworks/native/+/main/vulkan/libvulkan/driver.cpp>) · [OpenCL on Android: libOpenCL.so is "not accessible for the namespace" from a native program](<../android/app-sandbox/opencl-library-not-accessible-for-namespace.md>)

### anglebug.com

- [issue 343218484](<https://anglebug.com/343218484>) · [Qualcomm's driver rejects shaders with OpCopyLogical: "Shader compilation failed", VK_ERROR_UNKNOWN](<../graphics/adreno/opcopylogical-shader-compilation-failed.md>)

### bugs.launchpad.net

- [bug 2037417](<https://bugs.launchpad.net/maas-images/+bug/2037417>) · [On Ubuntu, mount -o ro=recursive leaves the mounts inside a folder writable](<../linux/system/ubuntu-mount-ro-recursive-leaves-submounts-writable.md>)

### bugzilla.kernel.org

- [bug 198605](<https://bugzilla.kernel.org/show_bug.cgi?id=198605>) · [Copying many small files to a FAT USB stick is slow because every close waits 0.1 s](<../linux/file-systems/copying-many-files-to-usb-stick-slow-vfat-flush.md>)

### bugzilla.mozilla.org

- [bug 1658900](<https://bugzilla.mozilla.org/show_bug.cgi?id=1658900>) · [Firefox for Linux doesn't use the hardware video encoder](<../linux/apps/firefox-no-hardware-video-encoding.md>)
- [bug 1696691](<https://bugzilla.mozilla.org/show_bug.cgi?id=1696691>) · [Chrome's GPU process exits with exit_code=256 and Firefox loses WebGL in an Android app once libpci3 is installed](<../android/app-sandbox/chrome-gpu-process-exits-libpci-installed.md>)
- [drawing errors with HDR on](<https://bugzilla.mozilla.org/buglist.cgi?quicksearch=ALL%20gfx.wayland.hdr>) · [HDR video looks like SDR in Firefox for Linux](<../linux/apps/firefox-hdr-video-looks-sdr-pref.md>)

### bugzilla.redhat.com

- [bug 2416721](<https://bugzilla.redhat.com/show_bug.cgi?id=2416721>) · [adb's server aborts when a USB phone is plugged in and ADB_LIBUSB=1 is set](<../android/adb-and-build-tools/adb-server-aborts-with-libusb-usb-device.md>)

### chromium.googlesource.com

- [2.5 by default](<https://chromium.googlesource.com/chromium/src/+/refs/tags/160.0.8171.0/ui/ozone/common/features.cc>) · [Chrome Dev scrolls too little on a touchpad and misses the swipe back on Wayland](<../linux/apps/chrome-dev-scrolls-less-on-touchpad.md>)
- [ANGLE's rule](<https://chromium.googlesource.com/angle/angle/+/2128904d0567f8630f2a96f2332949f42d45a451/src/libANGLE/renderer/vulkan/vk_renderer.cpp#6616>) · [Chrome and Firefox open black windows on Mali-G68](<../graphics/mali/chrome-firefox-black-windows-dynamic-state.md>)
- [Chromium's fling_booster.cc](<https://chromium.googlesource.com/chromium/src/+/main/ui/events/blink/fling_booster.cc>) · [Flicking again and again doesn't scroll faster in an app, although it does in Chrome](<../android/windows-and-input/repeated-flicks-do-not-speed-up-scrolling.md>)
- [commit 656330fb](<https://chromium.googlesource.com/chromium/src/+/656330fb3e0fe2674fbda89be09221745cf9afbb>) · [Chrome Dev scrolls too little on a touchpad and misses the swipe back on Wayland](<../linux/apps/chrome-dev-scrolls-less-on-touchpad.md>)
- [its video input preference list](<https://chromium.googlesource.com/chromium/src/+/d70a7b6e17f54f53032b2928976d59cd3be6fb3a/chrome/browser/media/prefs/capture_device_ranking.cc>) · [Chrome for Linux opens the front camera although the site asks for the rear one](<../linux/apps/chrome-opens-wrong-camera.md>)
- [media_switches.cc](<https://chromium.googlesource.com/chromium/src/+/refs/heads/main/media/base/media_switches.cc>) · [Chrome for Linux doesn't use the hardware H.264 encoder on a MediaTek phone](<../graphics/video-codecs/chrome-software-encoding-mediatek-h264-vbr-only.md>)
- [multiplies touchpad movement by 12](<https://chromium.googlesource.com/chromium/src/+/refs/tags/160.0.8171.0/ui/ozone/platform/wayland/host/wayland_pointer.cc>) · [Chrome Dev scrolls too little on a touchpad and misses the swipe back on Wayland](<../linux/apps/chrome-dev-scrolls-less-on-touchpad.md>)
- [same scroll path](<https://chromium.googlesource.com/chromium/src/+/refs/tags/160.0.8171.0/ui/ozone/platform/wayland/host/wayland_event_source.cc>) · [Chrome Dev scrolls too little on a touchpad and misses the swipe back on Wayland](<../linux/apps/chrome-dev-scrolls-less-on-touchpad.md>)
- [vaapi_video_encode_accelerator.cc](<https://chromium.googlesource.com/chromium/src/+/refs/heads/main/media/gpu/vaapi/vaapi_video_encode_accelerator.cc>) · [Chrome for Linux doesn't use the hardware H.264 encoder on a MediaTek phone](<../graphics/video-codecs/chrome-software-encoding-mediatek-h264-vbr-only.md>)
- [vaapi_wrapper.cc](<https://chromium.googlesource.com/chromium/src/+/refs/heads/main/media/gpu/vaapi/vaapi_wrapper.cc>) · [Two streams freeze in Discord or play at a low frame rate in Chrome](<../linux/apps/two-videos-freeze-chromium-vaapi-lock.md>) · [Chrome for Linux doesn't use the hardware H.264 encoder on a MediaTek phone](<../graphics/video-codecs/chrome-software-encoding-mediatek-h264-vbr-only.md>)
- [vk_renderer.cpp](<https://chromium.googlesource.com/angle/angle/+/refs/heads/main/src/libANGLE/renderer/vulkan/vk_renderer.cpp>) · [Qualcomm's driver rejects shaders with OpCopyLogical: "Shader compilation failed", VK_ERROR_UNKNOWN](<../graphics/adreno/opcopylogical-shader-compilation-failed.md>)
- [wayland_buffer_manager_host.cc](<https://chromium.googlesource.com/chromium/src/+/refs/heads/main/ui/ozone/platform/wayland/host/wayland_buffer_manager_host.cc>) · [Black blocks and old frames in Chrome for Linux when its buffers go to Android without a fence](<../android/display-and-capture/black-blocks-old-frames-missing-acquire-fence.md>)

### developer.android.com

- [AAudio](<https://developer.android.com/ndk/guides/audio/aaudio/aaudio>) · [Sound drops out only on Bluetooth headphones, because AAudio's callbacks are much larger](<../android/audio/bluetooth-sound-drops-large-aaudio-callbacks.md>)
- [ACTION_OPEN_DOCUMENT_TREE](<https://developer.android.com/training/data-storage/shared/documents-files>) · [USB stick is missing under /storage although Android has mounted it](<../android/storage-and-usb/usb-drive-has-no-public-path.md>)
- [AHardwareBuffer_recvHandleFromUnixSocket](<https://developer.android.com/ndk/reference/group/a-hardware-buffer#ahardwarebuffer_recvhandlefromunixsocket>) · [Flatpak Firefox opens a black window on Qualcomm's driver while other Flatpak apps work](<../graphics/adreno/firefox-flatpak-black-window-sandbox-recvmsg.md>)
- [Android 10 privacy changes](<https://developer.android.com/about/versions/10/privacy/changes#proc-net-filesystem>) · [ss, netstat and lsof -i list no ports in an Android app ("Cannot open netlink socket")](<../android/app-sandbox/ss-netstat-lsof-show-no-sockets.md>)
- [Android Dynamic Performance Framework](<https://developer.android.com/games/optimize/adpf>) · [Choose which threads to put in an Android performance hint session (ADPF)](<../hardware/cpu-and-thermal/choose-threads-for-android-performance-hints.md>)
- [Android's AGSL reference](<https://developer.android.com/develop/ui/views/graphics/agsl/agsl-quick-reference>) · [An AGSL float gives the wrong result for a sampled pixel but the right one for a uniform](<../graphics/adreno/agsl-float-sampled-pixels.md>)
- [Android's guide](<https://developer.android.com/training/sharing/send>) · [A shared file arrives with ".bin" added to its name](<../android/storage-and-usb/shared-file-saved-with-bin-extension.md>)
- [App memory limits](<https://developer.android.com/about/versions/17/behavior-changes-all>) · [Android 17 kills an app together with every program it started ("MemoryLimiter:AnonSwap")](<../android/app-sandbox/app-and-child-processes-killed-memory-limiter-android-17.md>)
- [application and service contexts](<https://developer.android.com/reference/android/content/Context#createWindowContext(int,%20android.os.Bundle)>) · [Camera preview is a quarter turn out, or an app gets the wrong screen size, while a monitor has focus](<../android/display-and-capture/screen-size-and-rotation-follow-focused-screen.md>)
- [Auto Backup guide](<https://developer.android.com/identity/data/autobackup>) · [Dozens of unrelated Android apps are killed within seconds overnight, foreground services included](<../android/app-sandbox/apps-killed-overnight-during-backup.md>)
- [BiometricPrompt](<https://developer.android.com/reference/android/hardware/biometrics/BiometricPrompt>) · [Permission or fingerprint prompt hides behind the app's own window, and the app waits forever](<../android/app-sandbox/permission-or-fingerprint-prompt-hidden-behind-app-window.md>)
- [bitrate modes of an encoder](<https://developer.android.com/reference/android/media/MediaCodecInfo.EncoderCapabilities>) · [Chrome for Linux doesn't use the hardware H.264 encoder on a MediaTek phone](<../graphics/video-codecs/chrome-software-encoding-mediatek-h264-vbr-only.md>)
- [CameraManager.AvailabilityCallback](<https://developer.android.com/reference/android/hardware/camera2/CameraManager.AvailabilityCallback>) · [The camera picture freezes when a second app opens the same camera](<../android/video/camera-stops-when-second-app-opens-it.md>)
- [Choreographer reference](<https://developer.android.com/ndk/reference/group/choreographer>) · [Android's refresh rate callback reports 90 Hz while the panel runs at 60 Hz](<../devices/oppo/oppo-coloros-refresh-rate-callback-misses-changes.md>)
- [CLASSIFICATION_TWO_FINGER_SWIPE](<https://developer.android.com/reference/android/view/MotionEvent#CLASSIFICATION_TWO_FINGER_SWIPE>) · [A two-finger touchpad swipe selects text instead of scrolling](<../android/windows-and-input/two-finger-swipe-selects-text.md>)
- [COLOR_FormatYUVP010](<https://developer.android.com/reference/android/media/MediaCodecInfo.CodecCapabilities#COLOR_FormatYUVP010>) · [10-bit video comes out of MediaCodec as 8-bit unless you ask for P010](<../android/video/ten-bit-video-becomes-eight-bit-p010.md>)
- [ComponentCallbacks.onLowMemory](<https://developer.android.com/reference/android/content/ComponentCallbacks#onLowMemory()>) · [onTrimMemory(TRIM_MEMORY_RUNNING_LOW) and onLowMemory are never called on Android 14 and later](<../android/app-sandbox/ontrimmemory-running-low-never-called-android-14.md>)
- [ComponentCallbacks2](<https://developer.android.com/reference/android/content/ComponentCallbacks2>) · [onTrimMemory(TRIM_MEMORY_RUNNING_LOW) and onLowMemory are never called on Android 14 and later](<../android/app-sandbox/ontrimmemory-running-low-never-called-android-14.md>)
- [Connect to a device over Wi-Fi](<https://developer.android.com/tools/adb#connect-to-a-device-over-wi-fi>) · [Connect adb to the device it runs on, after the port has changed](<../android/adb-and-build-tools/connect-adb-to-the-same-device.md>)
- [ContentResolver](<https://developer.android.com/reference/android/content/ContentResolver>) · [An Android app is killed with "DEPENDENCY DIED" when another app's ContentProvider crashes](<../android/app-sandbox/app-killed-when-content-provider-crashes.md>)
- [DocumentsContract](<https://developer.android.com/reference/android/provider/DocumentsContract>) · [renameDocument or createDocument makes "name (1)" instead of replacing the file or failing](<../android/storage-and-usb/saf-rename-or-create-makes-name-1-copy.md>) · [Creating many files in one folder through Android's file picker gets slower with every file](<../android/storage-and-usb/saf-create-many-files-in-one-folder-gets-slower.md>)
- [DragEvent.getLocalState()](<https://developer.android.com/reference/android/view/DragEvent#getLocalState()>) · [A drag from one window of an app to another is ignored, or never ends (getLocalState() is null)](<../android/windows-and-input/drag-between-own-windows-ignored-or-never-ends.md>)
- [exit history](<https://developer.android.com/reference/android/app/ApplicationExitInfo>) · [Dozens of unrelated Android apps are killed within seconds overnight, foreground services included](<../android/app-sandbox/apps-killed-overnight-during-backup.md>)
- [EXTRA_INITIAL_URI](<https://developer.android.com/reference/android/provider/DocumentsContract#EXTRA_INITIAL_URI>) · [USB stick is missing under /storage although Android has mounted it](<../android/storage-and-usb/usb-drive-has-no-public-path.md>)
- [FileObserver](<https://developer.android.com/reference/android/os/FileObserver>) · [FileObserver gets no events and reports no error](<../android/storage-and-usb/fileobserver-receives-no-events.md>)
- [frame rate guide](<https://developer.android.com/media/optimize/performance/frame-rate>) · [One window's 60 Hz request drops the whole app to 48 fps on a 144 Hz panel](<../hardware/displays/frame-rate-request-slows-whole-app.md>)
- [immediately or shortly after start](<https://developer.android.com/reference/android/media/MediaCodec>) · [HEVC video never shows its first frame when MediaCodec is flushed at startup](<../android/video/hevc-no-first-frame-after-early-flush.md>) · [Video is 1088 lines high instead of 1080, because MediaCodec doesn't know the size yet](<../android/video/mediacodec-output-size-unknown-before-first-frame.md>)
- [InetAddress.getLoopbackAddress](<https://developer.android.com/reference/java/net/InetAddress#getLoopbackAddress()>) · ["Connection refused" on 127.0.0.1 for a server bound to InetAddress.getLoopbackAddress()](<../android/app-sandbox/connection-refused-127-0-0-1-getloopbackaddress-ipv6.md>)
- [InputConnection.requestCursorUpdates](<https://developer.android.com/reference/android/view/inputmethod/InputConnection#requestCursorUpdates%28int%29>) · [Samsung Keyboard's Chinese candidates don't appear at the text cursor](<../devices/samsung/samsung-keyboard-candidates-ignore-cursor.md>)
- [InputMethodService.Insets](<https://developer.android.com/reference/android/inputmethodservice/InputMethodService.Insets>) · [Floating Gboard blocks taps along the bottom edge of the screen on Lenovo's ZUI](<../devices/lenovo/lenovo-zui-gboard-blocks-bottom-edge.md>)
- [JobService](<https://developer.android.com/reference/android/app/job/JobService>) · [Long background work, such as deleting many files, stops when the app leaves the screen](<../android/app-sandbox/background-delete-stops-when-app-leaves-screen.md>)
- [MAC address restrictions](<https://developer.android.com/identity/user-data-ids>) · [WebRTC calls find no ICE candidates and getifaddrs lists nothing in Linux programs on Android 11 or later](<../android/app-sandbox/chrome-webrtc-no-ice-candidates-netlink-refused.md>)
- [MediaProjection API](<https://developer.android.com/media/grow/media-projection>) · [Sharing the entire screen shows the tablet instead of the extended monitor](<../android/display-and-capture/entire-screen-share-misses-extended-monitor.md>) · [Android asks twice for permission when Chrome for Linux shares the screen once](<../android/display-and-capture/two-capture-dialogs-one-chrome-share.md>)
- [PARAMETER_KEY_REQUEST_SYNC_FRAME](<https://developer.android.com/reference/android/media/MediaCodec#PARAMETER_KEY_REQUEST_SYNC_FRAME>) · [Shared screen stays blurry after a window closes or a page scrolls on MediaTek's HEVC encoder](<../graphics/video-codecs/mediatek-hevc-blur.md>)
- [performance hint API](<https://developer.android.com/ndk/reference/group/a-performance-hint>) · [Android performance hints (ADPF) move an app's threads to slower cores and drop frames on the Honor LDY-AN00](<../devices/honor/honor-ldy-an00-adpf-hints-move-threads-to-slower-cores.md>) · [Choose which threads to put in an Android performance hint session (ADPF)](<../hardware/cpu-and-thermal/choose-threads-for-android-performance-hints.md>)
- [positive current for charging, in microamps](<https://developer.android.com/reference/android/os/BatteryManager#BATTERY_PROPERTY_CURRENT_NOW>) · [Battery monitor shows negative watts while charging, or 0 W, because the vendor reports current differently](<../hardware/cpu-and-thermal/battery-power-negative-or-zero-watts.md>)
- [preferredDisplayModeId](<https://developer.android.com/reference/android/view/WindowManager.LayoutParams#preferredDisplayModeId>) · [One window's 60 Hz request drops the whole app to 48 fps on a 144 Hz panel](<../hardware/displays/frame-rate-request-slows-whole-app.md>) · [Lenovo's ZUI undoes a refresh-rate limit set with adb](<../devices/lenovo/lenovo-zui-refresh-rate-setting-changes-by-itself.md>)
- [Processes and app lifecycle](<https://developer.android.com/guide/components/activities/process-lifecycle>) · [Long background work, such as deleting many files, stops when the app leaves the screen](<../android/app-sandbox/background-delete-stops-when-app-leaves-screen.md>)
- [registerFrameCommitCallback](<https://developer.android.com/reference/android/view/ViewTreeObserver#registerFrameCommitCallback%28java.lang.Runnable%29>) · [The previous app flashes when a full-screen panel closes onto another window](<../android/windows-and-input/previous-app-flashes-when-panel-closes.md>)
- [report 0 when it has no sample](<https://developer.android.com/reference/android/app/ApplicationExitInfo#getRss()>) · [Dozens of unrelated Android apps are killed within seconds overnight, foreground services included](<../android/app-sandbox/apps-killed-overnight-during-backup.md>)
- [requestUnbufferedDispatch](<https://developer.android.com/reference/android/view/View#requestUnbufferedDispatch(android.view.MotionEvent)>) · [A swipe sent to another program or device scrolls unevenly or stops without a fling](<../android/windows-and-input/forwarded-swipe-scrolls-unevenly-or-does-not-fling.md>)
- [scoped storage](<https://developer.android.com/training/data-storage#scoped-storage>) · [Scripts, symlinks and chmod don't work in Android's shared storage or on an SD card](<../android/storage-and-usb/shared-storage-scripts-symlinks-chmod.md>)
- [screen share protection](<https://developer.android.com/about/versions/15/behavior-changes-all#screenshare-protection>) · [Screen share turns black with "App content hidden from screen share for security"](<../android/display-and-capture/screen-share-black-one-time-code-notification.md>)
- [screenBrightness](<https://developer.android.com/reference/android/view/WindowManager.LayoutParams#screenBrightness>) · [A small floating window dims the whole screen as soon as it opens](<../android/display-and-capture/floating-window-dims-whole-screen-screenbrightness.md>)
- [setDefaultFocusHighlightEnabled](<https://developer.android.com/reference/android/view/View#setDefaultFocusHighlightEnabled%28boolean%29>) · [A whole pane or menu turns grey after a key press because of Android's focus highlight](<../android/windows-and-input/focus-highlight-greys-whole-pane.md>)
- [Sharing audio input](<https://developer.android.com/media/platform/sharing-audio-input>) · [The microphone records silence without an error](<../android/audio/microphone-records-silence.md>)
- [simpleperf](<https://developer.android.com/ndk/guides/simpleperf>) · [Scrolling a page of custom-drawn charts uses most of a CPU core](<../hardware/cpu-and-thermal/scrolling-custom-drawn-charts-uses-most-of-a-cpu-core.md>)
- [StorageManager.openProxyFileDescriptor](<https://developer.android.com/reference/android/os/storage/StorageManager>) · [ftruncate fails with ENOSYS on openProxyFileDescriptor files, and vim can leave old text at the end](<../android/storage-and-usb/proxy-file-descriptors-ftruncate-enosys-vim-old-text.md>) · [Small writes through openProxyFileDescriptor are about 40 times slower than to the file itself](<../android/storage-and-usb/proxy-file-descriptors-slow-small-writes.md>)
- [Support 16 KB page sizes](<https://developer.android.com/guide/practices/page-sizes>) · [libtermux.so isn't aligned for 16 KB pages](<../android/adb-and-build-tools/termux-terminal-emulator-16-kb-page-size.md>)
- [Support Direct Boot mode](<https://developer.android.com/privacy-and-security/direct-boot>) · [Turn on Wireless debugging after a restart, before the phone is unlocked](<../android/adb-and-build-tools/turn-on-wireless-debugging-before-first-unlock.md>) · [An SSH server in an app can't be reached after a restart until someone unlocks the device](<../android/app-sandbox/server-unreachable-after-restart-until-unlock.md>)
- [SurfaceControl.Transaction](<https://developer.android.com/reference/android/view/SurfaceControl.Transaction>) · [A pointer or overlay drawn by an app is invisible over its video or remote screen](<../android/windows-and-input/cursor-drawn-by-app-hidden-behind-surface-layers.md>)
- [SurfaceHolder.Callback2.surfaceRedrawNeededAsync](<https://developer.android.com/reference/android/view/SurfaceHolder.Callback2#surfaceRedrawNeededAsync%28android.view.SurfaceHolder,%20java.lang.Runnable%29>) · [A window flashes black around its old content while it is maximized on Lenovo's ZUI](<../devices/lenovo/lenovo-zui-maximize-shows-old-content.md>)
- [TaskDescription.Builder.setBackgroundColor](<https://developer.android.com/reference/android/app/ActivityManager.TaskDescription.Builder#setBackgroundColor%28int%29>) · [A translucent floating window shows flat grey behind it on Lenovo's ZUI](<../devices/lenovo/lenovo-zui-translucent-floating-window-shows-grey.md>)
- [Tasks and the back stack](<https://developer.android.com/guide/components/activities/tasks-and-back-stack>) · [Permission or fingerprint prompt hides behind the app's own window, and the app waits forever](<../android/app-sandbox/permission-or-fingerprint-prompt-hidden-behind-app-window.md>)
- [thermal status](<https://developer.android.com/reference/android/os/PowerManager#THERMAL_STATUS_NONE>) · [CPU runs at half speed while Android reports thermal status 0 (none) on a Snapdragon tablet](<../hardware/cpu-and-thermal/cpu-limits-while-thermal-status-none.md>)
- [TrafficStats](<https://developer.android.com/reference/android/net/TrafficStats>) · [Network traffic is counted twice when you add up /proc/net/dev on Android](<../android/adb-and-build-tools/network-traffic-counted-twice-proc-net-dev.md>)
- [TYPE_PROXIMITY](<https://developer.android.com/reference/android/hardware/Sensor#TYPE_PROXIMITY>) · [Samsung proximity sensor doesn't react when you cover the phone with your hand](<../devices/samsung/samsung-proximity-sensor-ignores-a-hand.md>)
- [until images are released](<https://developer.android.com/ndk/reference/group/media>) · [A screen share freezes for good with AMEDIA_IMGREADER_MAX_IMAGES_ACQUIRED (-30002)](<../android/video/screen-share-freezes-imagereader-limit.md>)
- [uses-native-library-element](<https://developer.android.com/guide/topics/manifest/uses-native-library-element>) · [OpenCL on Android: libOpenCL.so is "not accessible for the namespace" from a native program](<../android/app-sandbox/opencl-library-not-accessible-for-namespace.md>)
- [VideoCapabilities](<https://developer.android.com/reference/android/media/MediaCodecInfo.VideoCapabilities>) · [A 4K hardware decoder fails to start with -10000, although the phone's codec file lists 4K](<../graphics/video-codecs/decoder-size-limit-lower-than-vendor-xml.md>)
- [View.cancelDragAndDrop()](<https://developer.android.com/reference/android/view/View#cancelDragAndDrop()>) · [A drag from one window of an app to another is ignored, or never ends (getLocalState() is null)](<../android/windows-and-input/drag-between-own-windows-ignored-or-never-ends.md>)
- [VOICE_COMMUNICATION](<https://developer.android.com/reference/android/media/MediaRecorder.AudioSource#VOICE_COMMUNICATION>) · [Others hear a strong echo in calls because the app records with the generic microphone preset](<../android/audio/echo-in-calls-wrong-microphone-preset.md>)
- [VpnService](<https://developer.android.com/reference/android/net/VpnService>) · [wg-quick, OpenVPN or tailscaled can't create tun0 in an Android app](<../android/app-sandbox/linux-vpn-client-cannot-create-tun0.md>)
- [Window.setHideOverlayWindows](<https://developer.android.com/reference/android/view/Window#setHideOverlayWindows(boolean)>) · [An app's floating overlay disappears after adb install, while a Play Protect dialog is open](<../android/windows-and-input/overlays-disappear-while-play-protect-dialog-is-open.md>)
- [WindowInsets.Type.ime()](<https://developer.android.com/reference/android/view/WindowInsets.Type#ime()>) · [Gboard's floating toolbar becomes jerky while you drag it over another app](<../hardware/displays/gboard-floating-toolbar-drags-at-30-fps.md>)

### docs.appimage.org

- [errors about FUSE](<https://docs.appimage.org/user-guide/troubleshooting/fuse.html>) · [Docker, Podman, Flatpak, bubblewrap and AppImage fail in an Android app: no namespaces, mounts or FUSE](<../android/app-sandbox/containers-flatpak-fail-no-namespaces-mount-fuse.md>)

### docs.gtk.org

- [by name in its data folders](<https://docs.gtk.org/gtk3/class.CssProvider.html>) · [Obsidian from Flathub stays light after the system switches back to dark](<../linux/apps/obsidian-flatpak-stays-light-adwaita-dark-missing.md>)

### docs.kernel.org

- [Arm Framebuffer Compression modifiers](<https://docs.kernel.org/gpu/afbc.html>) · [An AHardwareBuffer reads as garbage on a MediaTek phone because it is compressed (AFBC)](<../graphics/mali/ahardwarebuffer-afbc-read-as-linear.md>)
- [frequency limits](<https://docs.kernel.org/admin-guide/pm/cpufreq.html>) · [CPU runs at half speed while Android reports thermal status 0 (none) on a Snapdragon tablet](<../hardware/cpu-and-thermal/cpu-limits-while-thermal-status-none.md>)
- [Landlock](<https://docs.kernel.org/userspace-api/landlock.html>) · [Landlock is missing on most Android devices (landlock_create_ruleset: ENOSYS), even with Android 17](<../android/app-sandbox/landlock-enosys-on-android-kernels.md>)
- [Linux control group documentation](<https://docs.kernel.org/admin-guide/cgroup-v2.html>) · [An app freezes on MagicOS, or an install stalls, although Android says the app is running](<../devices/honor/honor-magicos-freezes-running-app.md>)
- [P010](<https://docs.kernel.org/userspace-api/media/v4l/pixfmt-yuv-planar.html>) · [Ten-bit video differs slightly from software decoding on Mali-G615](<../graphics/mali/ten-bit-video-codes-too-high.md>) · [Green and magenta stripes in Chrome and Firefox video on Xclipse 940](<../graphics/xclipse/video-green-magenta-stripes.md>)
- [Seccomp BPF](<https://docs.kernel.org/userspace-api/seccomp_filter.html>) · [System calls get slower with every seccomp filter, and a rule on arguments turns the kernel's shortcut off](<../linux/system/seccomp-filters-slow-every-system-call.md>)
- [stateful decoder interface](<https://docs.kernel.org/userspace-api/media/v4l/dev-decoder.html>) · [Video is 1088 lines high instead of 1080, because MediaCodec doesn't know the size yet](<../android/video/mediacodec-output-size-unknown-before-first-frame.md>) · [A V4L2 client misses the last 50 or 51 frames of a VP9 clip that changes resolution](<../graphics/video-codecs/v4l2-vp9-missing-last-frames.md>)

### docs.mesa3d.org

- [Mesa Turnip](<https://docs.mesa3d.org/drivers/freedreno.html#turnip>) · [Blender shows the cube but no floor grid on Adreno 750](<../graphics/adreno/blender-grid-missing-adreno-750.md>) · [Blender's floor grid is missing on Adreno 829 and 830](<../graphics/adreno/blender-grid-missing-adreno-829.md>)
- [Mesa's 26.2 release notes](<https://docs.mesa3d.org/relnotes/26.2.0.html>) · [Zink doesn't start after updating to Mesa 26.2 on Xclipse, older Mali and older Adreno drivers](<../graphics/mesa/zink-26-2-needs-maintenance5.md>)
- [Rusticl](<https://docs.mesa3d.org/rusticl.html>) · [clinfo finds no OpenCL device with Mesa's rusticl on a phone's GPU](<../graphics/mesa/rusticl-opencl-no-device-zink.md>)
- [RUSTICL_ENABLE](<https://docs.mesa3d.org/envvars.html#envvar-RUSTICL_ENABLE>) · [clinfo finds no OpenCL device with Mesa's rusticl on a phone's GPU](<../graphics/mesa/rusticl-opencl-no-device-zink.md>)
- [Zink](<https://docs.mesa3d.org/drivers/zink.html>) · [Old OpenGL programs draw textures in one colour on Mali with Mesa Zink](<../graphics/mali/textures-one-colour-zink-fixed-function.md>) · [Blender shows the cube but no floor grid on Adreno 750](<../graphics/adreno/blender-grid-missing-adreno-750.md>) · [Blender's floor grid is missing on Adreno 829 and 830](<../graphics/adreno/blender-grid-missing-adreno-829.md>) · [Chromium apps scroll slowly on X11 because Mesa Zink copies every frame](<../graphics/mesa/chromium-slow-scrolling-x11-kopper-copies.md>) · [Some textures look blocky instead of smooth on Xclipse 940](<../graphics/mesa/linear-filtering-returns-one-texel.md>) · [Chrome and Firefox open black windows on Mali-G68](<../graphics/mali/chrome-firefox-black-windows-dynamic-state.md>) · [OpenGL silently runs on the CPU (llvmpipe) on an Adreno 619: Zink needs timeline semaphores](<../graphics/mesa/zink-software-rendering-no-timeline-semaphore-adreno-619.md>) · [OpenGL runs on the CPU (llvmpipe) on a Mali GPU: Zink needs nullDescriptor](<../graphics/mali/zink-software-rendering-no-null-descriptor.md>)

### docs.vulkan.org

- [linear filtering feature](<https://docs.vulkan.org/refpages/latest/refpages/source/VkFormatFeatureFlagBits.html>) · [Some textures look blocky instead of smooth on Xclipse 940](<../graphics/mesa/linear-filtering-returns-one-texel.md>)
- [shader interface matching](<https://docs.vulkan.org/spec/latest/chapters/interfaces.html#interfaces-iointerfaces-matching>) · [Pipelines fail with VK_ERROR_UNKNOWN on Qualcomm when shader values share a location](<../graphics/adreno/pipeline-vk-error-unknown-packed-varyings.md>)
- [Vulkan](<https://docs.vulkan.org/refpages/latest/refpages/source/VkImageDrmFormatModifierExplicitCreateInfoEXT.html>) · [Green and magenta stripes in Chrome and Firefox video on Xclipse 940](<../graphics/xclipse/video-green-magenta-stripes.md>)
- [Vulkan allows](<https://docs.vulkan.org/refpages/latest/refpages/source/VkImageCreateInfo.html>) · [White video and thumbnails in Chrome on Xclipse 940 with Mesa 26.2](<../graphics/xclipse/chrome-white-video-mesa-26-2.md>)

### documentation-service.arm.com

- [Arm erratum 3786926, page 25](<https://documentation-service.arm.com/static/6867b07546dc1e49e34b800d#page=25>) · [HDR video makes the whole browser flash on Mali-G615](<../graphics/mali/hdr-video-browser-flicker.md>)

### ffmpeg.org

- [FFmpeg's frame checksums](<https://ffmpeg.org/ffmpeg-formats.html#framemd5>) · [Ten-bit video differs slightly from software decoding on Mali-G615](<../graphics/mali/ten-bit-video-codes-too-high.md>) · [Green and magenta stripes in Chrome and Firefox video on Xclipse 940](<../graphics/xclipse/video-green-magenta-stripes.md>)

### flatpak.github.io

- [Settings interface](<https://flatpak.github.io/xdg-desktop-portal/docs/doc-org.freedesktop.portal.Settings.html>) · [Obsidian from Flathub stays light after the system switches back to dark](<../linux/apps/obsidian-flatpak-stays-light-adwaita-dark-missing.md>)
- [The ScreenCast portal](<https://flatpak.github.io/xdg-desktop-portal/docs/doc-org.freedesktop.portal.ScreenCast.html>) · [Discord's screen share button does nothing: "Unavailable cursor mode 2"](<../linux/apps/discord-share-button-does-nothing-cursor-mode.md>) · [Android asks twice for permission when Chrome for Linux shares the screen once](<../android/display-and-capture/two-capture-dialogs-one-chrome-share.md>)

### git.kernel.org

- [045fff619312](<https://git.kernel.org/linus/045fff619312>) · [Files on an NTFS drive lose data after writing with Linux's ntfs3](<../linux/file-systems/ntfs3-loses-data-on-ntfs-drives.md>)
- [099ef9ab9203](<https://git.kernel.org/linus/099ef9ab9203dff327f2d61e44773f9acbc01f13>) · [Files on an NTFS drive lose data after writing with Linux's ntfs3](<../linux/file-systems/ntfs3-loses-data-on-ntfs-drives.md>)
- [576248a34b92](<https://git.kernel.org/linus/576248a34b927e93b2fd3fff7df735ba73ad7d01>) · [Files on an NTFS drive lose data after writing with Linux's ntfs3](<../linux/file-systems/ntfs3-loses-data-on-ntfs-drives.md>)
- [a82fbf481513](<https://git.kernel.org/linus/a82fbf481513a9546c06c4120571f75555c04581>) · [Files on an NTFS drive lose data after writing with Linux's ntfs3](<../linux/file-systems/ntfs3-loses-data-on-ntfs-drives.md>)
- [commit 158978945f31](<https://git.kernel.org/linus/158978945f3173b8c1a88f8c5684a629736a57ac>) · [GTK3 apps ignore a Wayland compositor's keymap on kernels before 6.7](<../linux/x11-and-wayland/gtk3-ignores-compositor-keymap-before-linux-6-7.md>)
- [commit 8874ad7dae8d](<https://git.kernel.org/linus/8874ad7dae8d91d24cc87c545c0073b3b2da5688>) · [setxattr doesn't update a file's change time (ctime) on f2fs, so caches keep old attributes](<../linux/file-systems/file-change-time-not-updated-by-setxattr-f2fs.md>)
- [d7ea8495fd30](<https://git.kernel.org/linus/d7ea8495fd30>) · [Files on an NTFS drive lose data after writing with Linux's ntfs3](<../linux/file-systems/ntfs3-loses-data-on-ntfs-drives.md>)
- [do_proc_bulk](<https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/drivers/usb/core/devio.c>) · [A 1 MiB USB transfer fails with ENOMEM, and the USB stick stops answering until it is replugged](<../android/storage-and-usb/usb-bulk-transfer-1-mib-enomem-stick-stuck.md>)
- [f223ebffa185](<https://git.kernel.org/linus/f223ebffa185cc8da934333c5a31ff2d4f992dc9>) · [Files on an NTFS drive lose data after writing with Linux's ntfs3](<../linux/file-systems/ntfs3-loses-data-on-ntfs-drives.md>)
- [f35590ee26f5](<https://git.kernel.org/linus/f35590ee26f5722bfe12cdff14396c4c057a8f74>) · [Files on an NTFS drive lose data after writing with Linux's ntfs3](<../linux/file-systems/ntfs3-loses-data-on-ntfs-drives.md>)
- [kernel/seccomp.c](<https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/kernel/seccomp.c>) · [System calls get slower with every seccomp filter, and a rule on arguments turns the kernel's shortcut off](<../linux/system/seccomp-filters-slow-every-system-call.md>)

### github.com

- ["not on the roadmap"](<https://github.com/android/ndk/discussions/1890>) · [Android NDK on ARM64 Linux: arm_neon.h errors and "unable to find library -lgcc"](<../android/adb-and-build-tools/android-ndk-clang-errors-on-arm64-linux.md>)
- [#6020](<https://github.com/FEX-Emu/FEX/pull/6020>) · [x86 Chrome runs only with --no-sandbox under FEX](<../linux/fex-and-wine/fex-x86-chrome-sandbox-needs-seccomp.md>)
- [#6037](<https://github.com/FEX-Emu/FEX/pull/6037>) · [x86 Chrome runs only with --no-sandbox under FEX](<../linux/fex-and-wine/fex-x86-chrome-sandbox-needs-seccomp.md>)
- [2366](<https://github.com/termux/termux-app/issues/2366>) · [Programs started by an Android app die with SIGKILL and leave no crash dump: the 32-process phantom limit](<../android/app-sandbox/processes-killed-sigkill-phantom-process-limit.md>)
- [a report with Ubuntu 25.10](<https://github.com/termux/proot-distro/issues/561>) · [Terminal programs don't recognise their terminal with glibc 2.42 or later: ioctl TCGETS2 is refused](<../android/app-sandbox/terminal-programs-fail-glibc-2-42-tcgets2.md>)
- [again at that width, with the height from the first pass](<https://github.com/aosp-mirror/platform_frameworks_base/blob/android-15.0.0_r1/core/java/android/widget/LinearLayout.java#L1087-L1121>) · [A centred title shows only its first letters, such as "Con" for "Connecting…", in an Android LinearLayout](<../android/windows-and-input/title-cut-to-first-letters-linearlayout.md>)
- [Android 15's navigation controller](<https://github.com/aosp-mirror/platform_frameworks_base/blob/android-15.0.0_r1/core/java/android/inputmethodservice/NavigationBarController.java#L283-L328>) · [Floating Gboard blocks taps along the bottom edge of the screen on Lenovo's ZUI](<../devices/lenovo/lenovo-zui-gboard-blocks-bottom-edge.md>)
- [Armada's patch for the Adreno 650](<https://github.com/armada-os/armada/pull/1154>) · [The whole phone restarts while Chrome for Linux plays a 10-bit or HDR video on Adreno 619](<../graphics/adreno/chrome-hdr-video-restarts-phone-adreno-619.md>)
- [av1_vaapi_video_decoder_delegate.cc](<https://github.com/chromium/chromium/blob/main/media/gpu/vaapi/av1_vaapi_video_decoder_delegate.cc>) · [A VA-API video driver works in FFmpeg but fails in Chrome](<../graphics/video-codecs/vaapi-driver-works-in-ffmpeg-fails-in-chrome.md>)
- [Blender's grid fragment shader](<https://github.com/blender/blender/blob/v5.0.1/source/blender/draw/engines/overlay/shaders/overlay_grid_frag.glsl>) · [Blender shows the cube but no floor grid on Adreno 750](<../graphics/adreno/blender-grid-missing-adreno-750.md>) · [Blender's floor grid is missing on Adreno 829 and 830](<../graphics/adreno/blender-grid-missing-adreno-829.md>)
- [bubblewrap.c](<https://github.com/containers/bubblewrap/blob/main/bubblewrap.c>) · [Docker, Podman, Flatpak, bubblewrap and AppImage fail in an Android app: no namespaces, mounts or FUSE](<../android/app-sandbox/containers-flatpak-fail-no-namespaces-mount-fuse.md>)
- [Chrome 156's preview code](<https://github.com/chromium/chromium/blob/156.0.8078.47/chrome/browser/ui/views/media_preview/camera_preview/video_stream_view.cc#L119-L132>) · [Text reads backwards in Chrome's camera preview, even with the rear camera](<../linux/apps/chrome-rear-camera-preview-mirrored.md>)
- [commit 6fa36f7b](<https://github.com/termux/proot/commit/6fa36f7b4405dc08efc87139c0d926a3a3f98fd0>) · [Terminal programs don't recognise their terminal with glibc 2.42 or later: ioctl TCGETS2 is refused](<../android/app-sandbox/terminal-programs-fail-glibc-2-42-tcgets2.md>)
- [dxvk_device_info.cpp](<https://github.com/doitsujin/dxvk/blob/master/src/dxvk/dxvk_device_info.cpp>) · ["DXVK: No adapters found": Windows games don't start on Xclipse and Mali GPUs](<../graphics/xclipse/dxvk-no-adapters-found-bc-textures.md>)
- [FeatureFlagUtils.java](<https://github.com/aosp-mirror/platform_frameworks_base/blob/main/core/java/android/util/FeatureFlagUtils.java>) · [Programs started by an Android app die with SIGKILL and leave no crash dump: the 32-process phantom limit](<../android/app-sandbox/processes-killed-sigkill-phantom-process-limit.md>)
- [FFmpegDataEncoder.cpp](<https://github.com/mozilla-firefox/firefox/blob/main/dom/media/platforms/ffmpeg/FFmpegDataEncoder.cpp>) · [Firefox for Linux doesn't use the hardware video encoder](<../linux/apps/firefox-no-hardware-video-encoding.md>)
- [flatpak-system-helper.c](<https://github.com/flatpak/flatpak/blob/main/system-helper/flatpak-system-helper.c>) · [Flatpak installs fail without FUSE: "Could not unmount revokefs-fuse filesystem"](<../linux/system/flatpak-could-not-unmount-revokefs-fuse.md>)
- [GameNative/mesa #32](<https://github.com/GameNative/mesa/pull/32>) · [Chrome and Firefox open black windows on Mali-G68](<../graphics/mali/chrome-firefox-black-windows-dynamic-state.md>)
- [get_cpu_dll_name](<https://github.com/wine-mirror/wine/blob/master/dlls/wow64/syscall.c>) · [ARM64 Wine with FEX can't start 32-bit programs: "could not load kernel32.dll, status c0000135"](<../linux/fex-and-wine/wine-arm64-32-bit-programs-kernel32-c0000135.md>)
- [GfxInfo.cpp](<https://github.com/mozilla-firefox/firefox/blob/main/widget/gtk/GfxInfo.cpp>) · [HDR video looks like SDR in Firefox for Linux](<../linux/apps/firefox-hdr-video-looks-sdr-pref.md>)
- [issue 14](<https://github.com/droidc-dev/Selkie/issues/14>) · [WebRTC calls find no ICE candidates and getifaddrs lists nothing in Linux programs on Android 11 or later](<../android/app-sandbox/chrome-webrtc-no-ice-candidates-netlink-refused.md>)
- [issue 147](<https://github.com/droidc-dev/droidc/issues/147>) · [docker build, sudo, runc, sshd or a systemd unit fails with "Permission denied" (EACCES) in an Android app](<../android/app-sandbox/permission-denied-where-linux-programs-expect-unsupported.md>)
- [issue 15567](<https://github.com/ghostty-org/ghostty/issues/15567>) · [Programs started by an Electron app keep its old window buffers in memory](<../linux/apps/electron-child-processes-keep-window-buffers.md>)
- [Issue 2336](<https://github.com/FEX-Emu/FEX/issues/2336>) · [x86 Chrome runs only with --no-sandbox under FEX](<../linux/fex-and-wine/fex-x86-chrome-sandbox-needs-seccomp.md>)
- [issue 2459](<https://github.com/util-linux/util-linux/issues/2459>) · [lsblk -f shows no filesystem type, label or UUID in a container or chroot](<../linux/system/lsblk-shows-no-filesystem-type-without-udev.md>)
- [issue 39060](<https://github.com/oven-sh/bun/issues/39060>) · [Linux programs die with SIGSYS ("Bad system call") in an Android app: openat2, accept, clone3 and others](<../android/app-sandbox/programs-die-with-sigsys-bad-system-call.md>)
- [issue 4944](<https://github.com/doitsujin/dxvk/issues/4944>) · ["DXVK: No adapters found": Windows games don't start on Xclipse and Mali GPUs](<../graphics/xclipse/dxvk-no-adapters-found-bc-textures.md>)
- [its lock names](<https://github.com/containers/podman/blob/main/libpod/define/config.go>) · [Every podman command hangs after the Android app was killed: old locks in /dev/shm](<../android/app-sandbox/podman-hangs-after-app-was-killed-stale-locks.md>)
- [Linux 5.7](<https://github.com/torvalds/linux/blob/v5.7/fs/utimes.c>) · [utimensat with AT_EMPTY_PATH fails with EINVAL on Android's 5.4 kernels, so files keep the wrong time](<../linux/system/utimensat-at-empty-path-einval-before-linux-5-8.md>)
- [Linux 5.8](<https://github.com/torvalds/linux/blob/v5.8/fs/utimes.c>) · [utimensat with AT_EMPTY_PATH fails with EINVAL on Android's 5.4 kernels, so files keep the wrong time](<../linux/system/utimensat-at-empty-path-einval-before-linux-5-8.md>)
- [Linux 6.5](<https://github.com/torvalds/linux/blob/v6.5/fs/f2fs/xattr.c>) · [setxattr doesn't update a file's change time (ctime) on f2fs, so caches keep old attributes](<../linux/file-systems/file-change-time-not-updated-by-setxattr-f2fs.md>)
- [Linux 6.6](<https://github.com/torvalds/linux/blob/v6.6/fs/f2fs/xattr.c>) · [setxattr doesn't update a file's change time (ctime) on f2fs, so caches keep old attributes](<../linux/file-systems/file-change-time-not-updated-by-setxattr-f2fs.md>)
- [media-info.cpp](<https://github.com/gjasny/v4l-utils/blob/master/utils/common/media-info.cpp>) · ["Unable to detect what device /dev/video0 is": a camera works in browsers but not in v4l2-ctl](<../linux/system/virtual-camera-not-found-without-sysfs-udev.md>)
- [ntfs_volume_check_hiberfile](<https://github.com/tuxera/ntfs-3g/blob/edge/libntfs-3g/volume.c>) · [Linux's ntfs3 mounts a hibernated Windows drive for writing](<../linux/file-systems/ntfs3-writes-to-hibernated-windows-drive.md>)
- [ocl-icd's loader](<https://github.com/OCL-dev/ocl-icd/blob/master/ocl_icd_loader.c>) · [ocl-icd skips Qualcomm's libOpenCL.so, so clinfo shows no Adreno platform](<../graphics/adreno/opencl-icd-qualcomm-library-skipped.md>)
- [Phantom, cached and empty processes](<https://github.com/agnostic-apollo/Android-Docs/blob/master/en/docs/apps/processes/phantom-cached-and-empty-processes.md>) · [Programs started by an Android app die with SIGKILL and leave no crash dump: the 32-process phantom limit](<../android/app-sandbox/processes-killed-sigkill-phantom-process-limit.md>)
- [PhantomProcessList.java](<https://github.com/aosp-mirror/platform_frameworks_base/blob/main/services/core/java/com/android/server/am/PhantomProcessList.java>) · [Programs started by an Android app die with SIGKILL and leave no crash dump: the 32-process phantom limit](<../android/app-sandbox/processes-killed-sigkill-phantom-process-limit.md>)
- [PipeWire 1.6.2](<https://github.com/PipeWire/pipewire/blob/1.6.2/src/pipewire/pipewire.c#L699-L707>) · [An embedded PipeWire server crashes when the next client connects](<../linux/system/pipewire-startup-thread.md>)
- [pull request 3099](<https://github.com/util-linux/util-linux/pull/3099>) · [lsblk -f shows no filesystem type, label or UUID in a container or chroot](<../linux/system/lsblk-shows-no-filesystem-type-without-udev.md>)
- [pull request 7013](<https://github.com/Genymobile/scrcpy/pull/7013>) · [A mirrored Android screen runs at 60 Hz on a 90, 120 or 144 Hz panel](<../hardware/displays/mirrored-screen-stuck-at-60-hz.md>)
- [revokefs/main.c](<https://github.com/flatpak/flatpak/blob/main/revokefs/main.c>) · [Flatpak installs fail without FUSE: "Could not unmount revokefs-fuse filesystem"](<../linux/system/flatpak-could-not-unmount-revokefs-fuse.md>)
- [salframe.cxx](<https://github.com/LibreOffice/core/blob/master/vcl/unx/generic/window/salframe.cxx>) · [LibreOffice drops double letters from text that a tool types ("hello" becomes "helo")](<../linux/x11-and-wayland/libreoffice-double-letters-typed-once-x11.md>)
- [scm_check_creds](<https://github.com/torvalds/linux/blob/master/net/core/scm.c>) · ["Error sending credentials: Error sending message: Operation not permitted": GTK programs can't reach D-Bus](<../linux/system/gdbus-error-sending-credentials-not-permitted.md>)
- [scrcpy issue 4467](<https://github.com/Genymobile/scrcpy/issues/4467>) · [Screen mirroring over adb stays black on Samsung: NullPointerException in ActivityThread.getConfiguration](<../devices/samsung/samsung-nullpointerexception-getdisplayinfo-shell-tool.md>)
- [scrcpy project](<https://github.com/Genymobile/scrcpy>) · [Shared screen stays blurry after a window closes or a page scrolls on MediaTek's HEVC encoder](<../graphics/video-codecs/mediatek-hevc-blur.md>) · [A window disappears from scrcpy and other screen mirrors while you resize it on MagicOS](<../devices/honor/honor-magicos-resized-window-missing-from-mirror.md>) · [A screen share looks orange because Night Light is part of Android's screen capture](<../android/display-and-capture/screen-share-tinted-by-night-light.md>)
- [SDL_waylandvideo.c](<https://github.com/libsdl-org/SDL/blob/release-2.32.10/src/video/wayland/SDL_waylandvideo.c>) · [SDL2 programs don't start on Wayland: "The video driver did not add any displays"](<../linux/x11-and-wayland/sdl2-video-driver-did-not-add-any-displays.md>)
- [settings client](<https://github.com/GNOME/gtk/blob/gtk-3-24/gdk/x11/xsettings-client.c#L491-L527>) · [X11 apps are oversized on a tablet or after moving to a monitor](<../linux/x11-and-wayland/x11-apps-oversized.md>)
- [smooth scrolling](<https://github.com/termux/termux-app/issues/118>) · [A quick swipe scrolls much too far and stops abruptly in a terminal built on Termux's TerminalView](<../android/windows-and-input/termux-terminal-view-fling-scrolls-too-far.md>)
- [source](<https://github.com/flatpak/flatpak/commit/9a813ffba053>) · [Installing Flatpak or GNOME Software pulls in systemd, or leaves polkit out](<../linux/system/installing-flatpak-or-polkit-pulls-in-systemd.md>)
- [StaticPrefList.yaml](<https://github.com/mozilla-firefox/firefox/blob/main/modules/libpref/init/StaticPrefList.yaml>) · [HDR video looks like SDR in Firefox for Linux](<../linux/apps/firefox-hdr-video-looks-sdr-pref.md>)
- [stopping a glide with a touch](<https://github.com/termux/termux-app/issues/1990>) · [A quick swipe scrolls much too far and stops abruptly in a terminal built on Termux's TerminalView](<../android/windows-and-input/termux-terminal-view-fling-scrolls-too-far.md>)
- [TerminalSession.java](<https://github.com/termux/termux-app/blob/v0.118.0/terminal-emulator/src/main/java/com/termux/terminal/TerminalSession.java#L234-L264>) · [An app that uses Termux's terminal library kills itself when it closes a session](<../android/app-sandbox/closing-termux-session-kills-own-app.md>)
- [Termux #1539](<https://github.com/termux/termux-app/issues/1539>) · [Gboard types only Latin letters, with no Chinese and no emoji, in a terminal or remote-desktop app](<../android/windows-and-input/keyboard-no-chinese-or-emoji-in-password-type-field.md>)
- [Termux's first public commit](<https://github.com/termux/termux-app/commit/a18ee58f7>) · [A quick swipe scrolls much too far and stops abruptly in a terminal built on Termux's TerminalView](<../android/windows-and-input/termux-terminal-view-fling-scrolls-too-far.md>)
- [termux-app](<https://github.com/termux/termux-app>) · [libtermux.so isn't aligned for 16 KB pages](<../android/adb-and-build-tools/termux-terminal-emulator-16-kb-page-size.md>) · [A quick swipe scrolls much too far and stops abruptly in a terminal built on Termux's TerminalView](<../android/windows-and-input/termux-terminal-view-fling-scrolls-too-far.md>)
- [termux/termux-app#5443](<https://github.com/termux/termux-app/pull/5443>) · [A quick swipe scrolls much too far and stops abruptly in a terminal built on Termux's TerminalView](<../android/windows-and-input/termux-terminal-view-fling-scrolls-too-far.md>)
- [the block for older Mesa drivers](<https://github.com/chromium/chromium/commit/1a2701211fa4>) · [Two streams freeze in Discord or play at a low frame rate in Chrome](<../linux/apps/two-videos-freeze-chromium-vaapi-lock.md>)
- [the locks themselves](<https://github.com/containers/podman/blob/main/libpod/lock/shm/shm_lock.c>) · [Every podman command hangs after the Android app was killed: old locks in /dev/shm](<../android/app-sandbox/podman-hangs-after-app-was-killed-stale-locks.md>)
- [the parent's width](<https://github.com/aosp-mirror/platform_frameworks_base/blob/android-15.0.0_r1/core/java/android/widget/LinearLayout.java#L1991-L1996>) · [A centred title shows only its first letters, such as "Con" for "Connecting…", in an Android LinearLayout](<../android/windows-and-input/title-cut-to-first-letters-linearlayout.md>)
- [tmpfiles.d/etc.conf.in](<https://github.com/systemd/systemd/blob/main/tmpfiles.d/etc.conf.in>) · [fusermount3 -u fails with "failed to open /etc/mtab", or lvresize -r stops without a message, in a container](<../linux/system/fusermount3-lvresize-fail-without-etc-mtab.md>)
- [uncompressed_header and sequence_header_obu](<https://github.com/AOMediaCodec/av1-spec/blob/master/06.bitstream.syntax.md>) · [An AV1 screen share in a call is black, while other AV1 video plays](<../graphics/video-codecs/av1-screen-share-black-no-order-hints.md>)
- [util/fusermount.c](<https://github.com/libfuse/libfuse/blob/master/util/fusermount.c>) · [fusermount3 -u fails with "failed to open /etc/mtab", or lvresize -r stops without a message, in a container](<../linux/system/fusermount3-lvresize-fail-without-etc-mtab.md>)
- [va_dec_av1.h](<https://github.com/intel/libva/blob/master/va/va_dec_av1.h>) · [A VA-API video driver works in FFmpeg but fails in Chrome](<../graphics/video-codecs/vaapi-driver-works-in-ffmpeg-fails-in-chrome.md>)
- [wayland_wp_image_description.cc](<https://github.com/chromium/chromium/blob/main/ui/ozone/platform/wayland/host/wayland_wp_image_description.cc>) · [Chrome on Wayland keeps the screen in HDR mode, or uses twice the GPU time, for ordinary pages](<../linux/x11-and-wayland/chrome-hdr-mode-fp16-every-window.md>)
- [WaylandVsyncSource::VisibleWindowCallback](<https://github.com/mozilla-firefox/firefox/blob/main/widget/gtk/WaylandVsyncSource.cpp>) · [Firefox plays 30 fps video at about 20 fps because of the compositor's frame callback times](<../linux/x11-and-wayland/firefox-video-20-fps-frame-callback-clock.md>)
- [window manager lookup](<https://github.com/GNOME/gtk/blob/gtk-3-24/gdk/x11/gdkscreen-x11.c#L1427-L1476>) · [X11 apps are oversized on a tablet or after moving to a monitor](<../linux/x11-and-wayland/x11-apps-oversized.md>)
- [wine.inf.in](<https://github.com/wine-mirror/wine/blob/master/loader/wine.inf.in>) · [ARM64 Wine with FEX can't start 32-bit programs: "could not load kernel32.dll, status c0000135"](<../linux/fex-and-wine/wine-arm64-32-bit-programs-kernel32-c0000135.md>)
- [Workarounds.java](<https://github.com/Genymobile/scrcpy/blob/master/server/src/main/java/com/genymobile/scrcpy/Workarounds.java>) · [Screen mirroring over adb stays black on Samsung: NullPointerException in ActivityThread.getConfiguration](<../devices/samsung/samsung-nullpointerexception-getdisplayinfo-shell-tool.md>)

### gitlab.com

- [change of 22 November 2026](<https://gitlab.com/lvmteam/lvm2/-/commit/c28e06f8e3af78a347bd26ddea662c005319d2e7>) · [fusermount3 -u fails with "failed to open /etc/mtab", or lvresize -r stops without a message, in a container](<../linux/system/fusermount3-lvresize-fail-without-etc-mtab.md>)

### gitlab.freedesktop.org

- [00-mesa-defaults.conf](<https://gitlab.freedesktop.org/mesa/mesa/-/blob/main/src/util/00-mesa-defaults.conf>) · [Unigine Heaven is white in Wine: "#extension directive is not allowed in the middle of a shader"](<../graphics/mesa/unigine-heaven-white-scene-extension-directive.md>)
- [26.0.8](<https://gitlab.freedesktop.org/mesa/mesa/-/blob/mesa-26.0.8/src/gallium/drivers/zink/zink_screen.c>) · [Firefox scrolls at 35–40 fps because Zink waits for the GPU before it presents each frame](<../graphics/mesa/zink-waits-for-gpu-before-each-frame.md>) · [Chrome's GPU process exits with "Requested version is not supported" on Mali with Zink](<../graphics/mali/chrome-gpu-process-exits-no-vertex-divisor.md>)
- [26.2.0](<https://gitlab.freedesktop.org/mesa/mesa/-/blob/mesa-26.2.0/src/gallium/drivers/zink/zink_screen.c>) · [Firefox scrolls at 35–40 fps because Zink waits for the GPU before it presents each frame](<../graphics/mesa/zink-waits-for-gpu-before-each-frame.md>)
- [commit 0a2c3953](<https://gitlab.freedesktop.org/mesa/mesa/-/commit/0a2c39539488>) · [OpenGL runs on the CPU (llvmpipe) on a Mali GPU: Zink needs nullDescriptor](<../graphics/mali/zink-software-rendering-no-null-descriptor.md>)
- [commit 9ff0cd7b](<https://gitlab.freedesktop.org/mesa/mesa/-/commit/9ff0cd7b4dc9>) · [White video and thumbnails in Chrome on Xclipse 940 with Mesa 26.2](<../graphics/xclipse/chrome-white-video-mesa-26-2.md>)
- [commit cac48876](<https://gitlab.freedesktop.org/mesa/mesa/-/commit/cac48876e077>) · [Zink doesn't start after updating to Mesa 26.2 on Xclipse, older Mali and older Adreno drivers](<../graphics/mesa/zink-26-2-needs-maintenance5.md>)
- [commit d269471a](<https://gitlab.freedesktop.org/mesa/mesa/-/commit/d269471a307a>) · [Firefox scrolls at 35–40 fps because Zink waits for the GPU before it presents each frame](<../graphics/mesa/zink-waits-for-gpu-before-each-frame.md>)
- [fbo-copyteximage-simple](<https://gitlab.freedesktop.org/mesa/piglit/-/blob/6713420eb0791f07f6f589bd6b70184b432cf092/tests/fbo/fbo-copyteximage-simple.c#L31-36>) · [Old OpenGL programs draw textures in one colour on Mali with Mesa Zink](<../graphics/mali/textures-one-colour-zink-fixed-function.md>)
- [impl-client.c](<https://gitlab.freedesktop.org/pipewire/pipewire/-/blob/1.6.2/src/pipewire/impl-client.c>) · [Every program hangs when it connects to a small or embedded PipeWire server](<../linux/system/pipewire-clients-hang-no-access-module.md>)
- [issue 93](<https://gitlab.freedesktop.org/xorg/lib/libxcb/-/work_items/93>) · [X11 apps can't open display :0 in a Linux environment on Android](<../linux/x11-and-wayland/x11-apps-cannot-open-display-0-on-android.md>)
- [Kopper's readback counter](<https://gitlab.freedesktop.org/mesa/mesa/-/blob/mesa-26.0.8/src/gallium/drivers/zink/zink_kopper.c#L985-998>) · [Chromium apps scroll slowly on X11 because Mesa Zink copies every frame](<../graphics/mesa/chromium-slow-scrolling-x11-kopper-copies.md>)
- [later change](<https://gitlab.freedesktop.org/xorg/lib/libxcb/-/merge_requests/66>) · [X11 apps can't open display :0 in a Linux environment on Android](<../linux/x11-and-wayland/x11-apps-cannot-open-display-0-on-android.md>)
- [merge request 19316](<https://gitlab.freedesktop.org/mesa/mesa/-/merge_requests/19316>) · [The whole phone restarts while Chrome for Linux plays a 10-bit or HDR video on Adreno 619](<../graphics/adreno/chrome-hdr-video-restarts-phone-adreno-619.md>)
- [merge request 2119](<https://gitlab.freedesktop.org/xorg/xserver/-/merge_requests/2119>) · [Clicks in X11 apps land above and to the left of the pointer in a large Xwayland window](<../linux/x11-and-wayland/xwayland-clicks-land-off-target.md>)
- [merge request 35722](<https://gitlab.freedesktop.org/mesa/mesa/-/merge_requests/35722>) · [OpenGL runs on the CPU (llvmpipe) on a Mali GPU: Zink needs nullDescriptor](<../graphics/mali/zink-software-rendering-no-null-descriptor.md>)
- [merge request 40212](<https://gitlab.freedesktop.org/mesa/mesa/-/merge_requests/40212>) · [White video and thumbnails in Chrome on Xclipse 940 with Mesa 26.2](<../graphics/xclipse/chrome-white-video-mesa-26-2.md>) · [Chrome's window is scrambled on Adreno when a shared buffer is imported as OPAQUE_FD too](<../graphics/adreno/chrome-scrambled-ahardwarebuffer-opaque-fd.md>)
- [merge request 41444](<https://gitlab.freedesktop.org/mesa/mesa/-/merge_requests/41444>) · [Zink doesn't start after updating to Mesa 26.2 on Xclipse, older Mali and older Adreno drivers](<../graphics/mesa/zink-26-2-needs-maintenance5.md>)
- [merge request 41729](<https://gitlab.freedesktop.org/mesa/mesa/-/merge_requests/41729>) · [Zink doesn't start after updating to Mesa 26.2 on Xclipse, older Mali and older Adreno drivers](<../graphics/mesa/zink-26-2-needs-maintenance5.md>)
- [merge request 45723](<https://gitlab.freedesktop.org/mesa/mesa/-/merge_requests/45723>) · [Firefox scrolls at 35–40 fps because Zink waits for the GPU before it presents each frame](<../graphics/mesa/zink-waits-for-gpu-before-each-frame.md>)
- [Mesa !45088](<https://gitlab.freedesktop.org/mesa/mesa/-/merge_requests/45088>) · [Blender's solid view loses its objects on Adreno with threaded OpenGL](<../graphics/adreno/blender-solid-objects-missing-glthread.md>)
- [Mesa !45224](<https://gitlab.freedesktop.org/mesa/mesa/-/merge_requests/45224>) · [Black triangles cover part of Chrome after the on-screen keyboard closes, with Mesa Zink](<../graphics/mesa/chrome-black-wedges-zink-pipeline.md>)
- [Mesa !45852](<https://gitlab.freedesktop.org/mesa/mesa/-/merge_requests/45852>) · [ChatGPT's window repeats part of a message with Mesa Zink](<../graphics/mesa/zink-repeats-part-of-window.md>)
- [Mesa commit acd939b2](<https://gitlab.freedesktop.org/mesa/mesa/-/commit/acd939b2b3f36637389bd31a174996e3eb32f0f8>) · [Chromium apps scroll slowly on X11 because Mesa Zink copies every frame](<../graphics/mesa/chromium-slow-scrolling-x11-kopper-copies.md>)
- [module-access.c](<https://gitlab.freedesktop.org/pipewire/pipewire/-/blob/1.6.2/src/modules/module-access.c>) · [Every program hangs when it connects to a small or embedded PipeWire server](<../linux/system/pipewire-clients-hang-no-access-module.md>)
- [os/connection.c](<https://gitlab.freedesktop.org/xorg/xserver/-/blob/main/os/connection.c>) · [Xwayland exits right after it reports its display number (-displayfd)](<../linux/x11-and-wayland/xwayland-exits-when-displayfd-pipe-closes.md>)
- [Piglit fixed](<https://gitlab.freedesktop.org/mesa/piglit/-/commit/6713420eb0791f07f6f589bd6b70184b432cf092>) · [Some textures look blocky instead of smooth on Xclipse 940](<../graphics/mesa/linear-filtering-returns-one-texel.md>)
- [stream.c](<https://gitlab.freedesktop.org/pipewire/pipewire/-/blob/1.6.2/src/pipewire/stream.c>) · [The picture runs ahead of the sound with a custom PipeWire output](<../linux/system/pipewire-video-ahead-of-sound-sink-latency.md>)
- [the last one noted](<https://gitlab.freedesktop.org/mesa/mesa/-/merge_requests/44200>) · [White rectangles cover the sidebar in Firefox's settings on Turnip](<../graphics/adreno/firefox-settings-sidebar-white-rectangles-turnip.md>)
- [tu_knl_kgsl.cc](<https://gitlab.freedesktop.org/mesa/mesa/-/blob/main/src/freedreno/vulkan/tu_knl_kgsl.cc>) · [Turnip: vkCreateSwapchainKHR fails with ErrorOutOfDeviceMemory in a chroot or container](<../graphics/mesa/turnip-swapchain-out-of-device-memory-dma-heap.md>)
- [xdg-output protocol](<https://gitlab.freedesktop.org/wayland/wayland-protocols/-/blob/main/unstable/xdg-output/xdg-output-unstable-v1.xml>) · [SDL2 programs don't start on Wayland: "The video driver did not add any displays"](<../linux/x11-and-wayland/sdl2-video-driver-did-not-add-any-displays.md>)
- [xmlconfig.c](<https://gitlab.freedesktop.org/mesa/mesa/-/blob/main/src/util/xmlconfig.c>) · [Unigine Heaven is white in Wine: "#extension directive is not allowed in the middle of a shader"](<../graphics/mesa/unigine-heaven-white-scene-extension-directive.md>)
- [zink_screen.c](<https://gitlab.freedesktop.org/mesa/mesa/-/blob/main/src/gallium/drivers/zink/zink_screen.c>) · [OpenGL silently runs on the CPU (llvmpipe) on an Adreno 619: Zink needs timeline semaphores](<../graphics/mesa/zink-software-rendering-no-timeline-semaphore-adreno-619.md>) · [Firefox is black or its icons are garbled with Zink on Qualcomm's driver 512.762](<../graphics/adreno/firefox-black-garbled-extended-dynamic-state.md>)

### gitlab.gnome.org

- [3.24.13](<https://gitlab.gnome.org/GNOME/gtk/-/blob/3.24.13/gdk/wayland/gdkselection-wayland.c>) · [Text copied in Firefox or another GTK 3 app never reaches the clipboard bridge ("Broken pipe")](<../linux/x11-and-wayland/gtk3-copied-text-lost-broken-pipe.md>)
- [3.24.14](<https://gitlab.gnome.org/GNOME/gtk/-/blob/3.24.14/gdk/wayland/gdkselection-wayland.c>) · [Text copied in Firefox or another GTK 3 app never reaches the clipboard bridge ("Broken pipe")](<../linux/x11-and-wayland/gtk3-copied-text-lost-broken-pipe.md>)
- [g_unix_connection_send_credentials](<https://gitlab.gnome.org/GNOME/glib/-/blob/main/gio/gunixconnection.c>) · ["Error sending credentials: Error sending message: Operation not permitted": GTK programs can't reach D-Bus](<../linux/system/gdbus-error-sending-credentials-not-permitted.md>)
- [gdkwindow-wayland.c](<https://gitlab.gnome.org/GNOME/gtk/-/blob/gtk-3-24/gdk/wayland/gdkwindow-wayland.c>) · [A compositor uses a whole CPU core while a GTK 3 app such as Firefox is open](<../linux/x11-and-wayland/gtk3-busy-loop-kde-decoration-request.md>)
- [issue 3344](<https://gitlab.gnome.org/GNOME/glib/-/issues/3344>) · ["Failed to close file descriptor for child process": close_range returns EINVAL on an Android 5.4 kernel](<../android/app-sandbox/close-range-einval-glib-cannot-start-programs.md>)
- [the messages it knows, 2.1.1](<https://gitlab.gnome.org/GNOME/glycin/-/blob/2.1.1/glycin/src/sandbox.rs>) · [GTK apps abort at their first icon: "Loader process exited early with status '1'"](<../linux/system/gtk-apps-abort-glycin-bwrap-loader-exited-early.md>)

### gitlab.winehq.org

- [hlsl.y](<https://gitlab.winehq.org/wine/vkd3d/-/blob/master/libs/vkd3d-shader/hlsl.y>) · [A Windows program's shaders don't compile in Wine: E5017 "Double-to-integer conversion", "asdouble" is not defined](<../linux/fex-and-wine/wine-hlsl-shaders-fail-e5017-d3dcompiler.md>)

### invent.kde.org

- [the protocol](<https://invent.kde.org/libraries/plasma-wayland-protocols/-/blob/master/src/protocols/server-decoration.xml>) · [A compositor uses a whole CPU core while a GTK 3 app such as Firefox is open](<../linux/x11-and-wayland/gtk3-busy-loop-kde-decoration-request.md>)

### issuetracker.google.com

- [205156966](<https://issuetracker.google.com/issues/205156966>) · [Programs started by an Android app die with SIGKILL and leave no crash dump: the 32-process phantom limit](<../android/app-sandbox/processes-killed-sigkill-phantom-process-limit.md>)

### lists.mindrot.org

- [change the default](<https://lists.mindrot.org/pipermail/openssh-unix-dev/2026-April/042419.html>) · [SSH connects, then stops with "Connection timed out during banner exchange" (OpenSSH 10.1 and later)](<../linux/system/ssh-times-out-during-banner-exchange-ipqos-ef.md>)
- [reported the same fault](<https://lists.mindrot.org/pipermail/openssh-unix-dev/2025-October/042212.html>) · [SSH connects, then stops with "Connection timed out during banner exchange" (OpenSSH 10.1 and later)](<../linux/system/ssh-times-out-during-banner-exchange-ipqos-ef.md>)
- [the marked packets came through again](<https://lists.mindrot.org/pipermail/openssh-unix-dev/2026-February/042358.html>) · [SSH connects, then stops with "Connection timed out during banner exchange" (OpenSSH 10.1 and later)](<../linux/system/ssh-times-out-during-banner-exchange-ipqos-ef.md>)

### man.openbsd.org

- [IPQoS in sshd_config](<https://man.openbsd.org/sshd_config#IPQoS>) · [SSH connects, then stops with "Connection timed out during banner exchange" (OpenSSH 10.1 and later)](<../linux/system/ssh-times-out-during-banner-exchange-ipqos-ef.md>)

### man7.org

- [inotify(7)](<https://man7.org/linux/man-pages/man7/inotify.7.html>) · [FileObserver gets no events and reports no error](<../android/storage-and-usb/fileobserver-receives-no-events.md>)
- [mount_setattr(2)](<https://man7.org/linux/man-pages/man2/mount_setattr.2.html>) · [On Ubuntu, mount -o ro=recursive leaves the mounts inside a folder writable](<../linux/system/ubuntu-mount-ro-recursive-leaves-submounts-writable.md>)
- [signal(7)](<https://man7.org/linux/man-pages/man7/signal.7.html>) · [epoll_wait returns EINTR without any signal after an Android app was in the background](<../android/app-sandbox/epoll-wait-eintr-after-app-was-frozen.md>) · ["Broken pipe" errors and private files from Linux programs started by an Android app](<../android/app-sandbox/linux-programs-from-android-app-ignore-sigpipe.md>)
- [utimensat(2)](<https://man7.org/linux/man-pages/man2/utimensat.2.html>) · [utimensat with AT_EMPTY_PATH fails with EINVAL on Android's 5.4 kernels, so files keep the wrong time](<../linux/system/utimensat-at-empty-path-einval-before-linux-5-8.md>)

### perfetto.dev

- [Perfetto](<https://perfetto.dev/docs/>) · [A window flashes black around its old content while it is maximized on Lenovo's ZUI](<../devices/lenovo/lenovo-zui-maximize-shows-old-content.md>) · [Android performance hints (ADPF) move an app's threads to slower cores and drop frames on the Honor LDY-AN00](<../devices/honor/honor-ldy-an00-adpf-hints-move-threads-to-slower-cores.md>) · [Chrome in a Linux environment gets lower CPU clocks than Android's Chrome on the Honor LDY-AN00](<../devices/honor/honor-chrome-clock-limits.md>) · [Firefox scrolls at 35–40 fps because Zink waits for the GPU before it presents each frame](<../graphics/mesa/zink-waits-for-gpu-before-each-frame.md>) · [Opening or updating a list takes a third of a second because nested LinearLayouts measure each row many times](<../hardware/cpu-and-thermal/nested-linearlayout-measures-rows-many-times.md>)
- [Perfetto scheduling trace](<https://perfetto.dev/docs/data-sources/cpu-scheduling>) · [An app freezes on MagicOS, or an install stalls, although Android says the app is running](<../devices/honor/honor-magicos-freezes-running-app.md>)

### piglit.freedesktop.org

- [Piglit](<https://piglit.freedesktop.org/>) · [Old OpenGL programs draw textures in one colour on Mali with Mesa Zink](<../graphics/mali/textures-one-colour-zink-fixed-function.md>) · [Some textures look blocky instead of smooth on Xclipse 940](<../graphics/mesa/linear-filtering-returns-one-texel.md>) · [Chrome and Firefox open black windows on Mali-G68](<../graphics/mali/chrome-firefox-black-windows-dynamic-state.md>) · [GL_LUMINANCE4_ALPHA4 textures swap brightness and transparency on Mali and Xclipse](<../graphics/mesa/luminance4-alpha4-swapped.md>) · [Tessellated shapes are missing in OpenGL programs on Mali with Mesa Zink](<../graphics/mali/tessellation-draws-nothing-zink.md>) · [Pipelines fail with VK_ERROR_UNKNOWN on Qualcomm when shader values share a location](<../graphics/adreno/pipeline-vk-error-unknown-packed-varyings.md>)

### projects.blender.org

- [81e6c8ab](<https://projects.blender.org/blender/blender/commit/81e6c8ab2977058f1027b9628a5be9aa707fd1f9>) · [Blender's Vulkan backend crashes when the swapchain has more images than it expects](<../linux/apps/blender-vulkan-crash-swapchain-images.md>)
- [Blender #147176](<https://projects.blender.org/blender/blender/issues/147176>) · [Blender EEVEE renders too dark on Adreno because the world light is missing](<../graphics/adreno/blender-eevee-world-light-too-dark.md>)

### registry.khronos.org

- [cl_khr_icd](<https://registry.khronos.org/OpenCL/specs/3.0-unified/html/OpenCL_Ext.html#cl_khr_icd>) · [ocl-icd skips Qualcomm's libOpenCL.so, so clinfo shows no Adreno platform](<../graphics/adreno/opencl-icd-qualcomm-library-skipped.md>)
- [EGL extension](<https://registry.khronos.org/EGL/extensions/EXT/EGL_EXT_image_dma_buf_import.txt>) · [Green and magenta stripes in Chrome and Firefox video on Xclipse 940](<../graphics/xclipse/video-green-magenta-stripes.md>)
- [OpCopyLogical](<https://registry.khronos.org/SPIR-V/specs/unified1/SPIRV.html#OpCopyLogical>) · [Qualcomm's driver rejects shaders with OpCopyLogical: "Shader compilation failed", VK_ERROR_UNKNOWN](<../graphics/adreno/opcopylogical-shader-compilation-failed.md>)
- [OpName](<https://registry.khronos.org/SPIR-V/specs/unified1/SPIRV.html#OpName>) · [Pipeline creation fails on Qualcomm when two fragment shader outputs have the same name](<../graphics/adreno/two-fragment-outputs-same-name-pipeline-fails.md>)
- [VK_EXT_vertex_attribute_divisor](<https://registry.khronos.org/vulkan/specs/latest/man/html/VK_EXT_vertex_attribute_divisor.html>) · [Chrome's GPU process exits with "Requested version is not supported" on Mali with Zink](<../graphics/mali/chrome-gpu-process-exits-no-vertex-divisor.md>)
- [VkBindImageMemoryInfo](<https://registry.khronos.org/vulkan/specs/latest/man/html/VkBindImageMemoryInfo.html>) · [Every video frame fails to import on Mali r44p1: VK_ERROR_INVALID_DRM_FORMAT_MODIFIER_PLANE_LAYOUT_EXT](<../graphics/mali/video-frames-fail-nonzero-plane-offset.md>)
- [VkImageDrmFormatModifierExplicitCreateInfoEXT](<https://registry.khronos.org/vulkan/specs/latest/man/html/VkImageDrmFormatModifierExplicitCreateInfoEXT.html>) · [Every video frame fails to import on Mali r44p1: VK_ERROR_INVALID_DRM_FORMAT_MODIFIER_PLANE_LAYOUT_EXT](<../graphics/mali/video-frames-fail-nonzero-plane-offset.md>)

### salsa.debian.org

- [systemd-resolved.postinst](<https://salsa.debian.org/systemd-team/systemd/-/blob/debian/master/debian/systemd-resolved.postinst>) · [Name lookups fail after apt install systemd in a container or chroot: systemd-resolved takes over /etc/resolv.conf](<../linux/system/installing-systemd-breaks-dns-systemd-resolved.md>)

### shizuku.rikka.app

- [user manual](<https://shizuku.rikka.app/guide/setup/>) · [adb can't grant permissions on ColorOS, and installs wait for a tap on the phone](<../devices/oppo/oppo-coloros-adb-installs-and-permissions.md>)

### source.android.com

- [Adoptable storage](<https://source.android.com/docs/core/storage/adoptable>) · [USB stick is missing under /storage although Android has mounted it](<../android/storage-and-usb/usb-drive-has-no-public-path.md>)
- [Cgroup abstraction layer](<https://source.android.com/docs/core/perf/cgroups>) · [Programs started by an Android app keep the CPU cores the app had when it started them](<../hardware/cpu-and-thermal/build-keeps-cores-it-started-with-cpuset.md>)
- [Hardware Composer overview](<https://source.android.com/docs/core/graphics/hwc>) · [dumpsys SurfaceFlinger shows CLIENT: why Android draws a window on the GPU although its buffer is fine](<../android/display-and-capture/surfaceflinger-client-composition.md>)
- [Memory Limiter](<https://source.android.com/docs/core/perf/memory-limiter>) · [Android 17 kills an app together with every program it started ("MemoryLimiter:AnonSwap")](<../android/app-sandbox/app-and-child-processes-killed-memory-limiter-android-17.md>)
- [namespaces for native libraries](<https://source.android.com/docs/core/permissions/namespaces_libraries>) · [OpenCL on Android: libOpenCL.so is "not accessible for the namespace" from a native program](<../android/app-sandbox/opencl-library-not-accessible-for-namespace.md>)
- [Storage and FUSE](<https://source.android.com/docs/core/storage/scoped>) · [Scripts, symlinks and chmod don't work in Android's shared storage or on an SD card](<../android/storage-and-usb/shared-storage-scripts-symlinks-chmod.md>)
- [Thermal mitigation](<https://source.android.com/docs/core/power/thermal-mitigation>) · [A temperature monitor warns too early, too late or not at all: every device has its own limits](<../hardware/cpu-and-thermal/thermal-thresholds-differ-dumpsys-formats.md>)

### support.mozilla.org

- [Mozilla's instructions](<https://support.mozilla.org/en-US/kb/install-firefox-linux>) · [apt install firefox installs no browser in a container or Android app: "System doesn't have a working snapd"](<../linux/apps/ubuntu-firefox-no-working-snapd.md>)

### tailscale.com

- [Userspace networking mode](<https://tailscale.com/kb/1112/userspace-networking>) · [wg-quick, OpenVPN or tailscaled can't create tun0 in an Android app](<../android/app-sandbox/linux-vpn-client-cannot-create-tun0.md>)

### wayland.app

- [color management protocol](<https://wayland.app/protocols/color-management-v1>) · [Chrome on Wayland keeps the screen in HDR mode, or uses twice the GPU time, for ordinary pages](<../linux/x11-and-wayland/chrome-hdr-mode-fp16-every-window.md>)
- [wl_surface.frame](<https://wayland.app/protocols/wayland#wl_surface:request:frame>) · [Firefox plays 30 fps video at about 20 fps because of the compositor's frame callback times](<../linux/x11-and-wayland/firefox-video-20-fps-frame-callback-clock.md>)

### webrtc.googlesource.com

- [libaom_av1_encoder.cc](<https://webrtc.googlesource.com/src/+/refs/heads/main/modules/video_coding/codecs/av1/libaom_av1_encoder.cc>) · [An AV1 screen share in a call is black, while other AV1 video plays](<../graphics/video-codecs/av1-screen-share-black-no-order-hints.md>)

### www.honor.com

- [multi-window support page](<https://www.honor.com/cn/support/content/zh-cn15895130/>) · [Opening a third floating window makes the oldest one disappear on Honor's MagicOS](<../devices/honor/honor-magicos-third-floating-window-hides-oldest.md>)

### www.oled-a.org

- [OLED Association](<https://www.oled-a.org/samsungrsquos-implementation-of-vrr-on-ltpo-panels_020720.html>) · [The Honor MagicPad 4 (YLE-W09) ignores an app's refresh rate request](<../devices/honor/honor-yle-w09-refresh-rate-requests.md>)

### www.openssh.com

- [OpenSSH 10.1 release notes](<https://www.openssh.com/txt/release-10.1>) · [SSH connects, then stops with "Connection timed out during banner exchange" (OpenSSH 10.1 and later)](<../linux/system/ssh-times-out-during-banner-exchange-ipqos-ef.md>)

### www.rfc-editor.org

- [RFC 3246](<https://www.rfc-editor.org/rfc/rfc3246#section-3>) · [SSH connects, then stops with "Connection timed out during banner exchange" (OpenSSH 10.1 and later)](<../linux/system/ssh-times-out-during-banner-exchange-ipqos-ef.md>)

### www.w3.org

- [scalability mode](<https://www.w3.org/TR/webrtc-svc/>) · [MediaTek's VP9 decoder fails with -10000 before the first picture of a stream with three spatial layers (L3T3_KEY)](<../graphics/video-codecs/mediatek-vp9-spatial-layers-decoder-error.md>)

### www.x.org

- [Input focus](<https://www.x.org/releases/current/doc/libX11/libX11/libX11.html#Controlling_Input_Focus>) · [LibreOffice takes no typing after its Welcome dialog closes under Xwayland](<../linux/x11-and-wayland/no-keyboard-input-after-x11-dialog-closes.md>)

## Resolved upstream

### docs.kernel.org

- [ARM64 documentation](<https://docs.kernel.org/arch/arm64/elf_hwcaps.html>) · [Firefox's hardware video stops with SIGILL in llvmpipe on ARM64](<../graphics/mesa/llvmpipe-sigill-without-sve.md>)

### docs.mesa3d.org

- [26.2.5](<https://docs.mesa3d.org/relnotes/26.2.5.html>) · [Discord's channel icons turn into solid squares with Mesa Zink](<../graphics/mesa/discord-icons-solid-squares.md>)
- [llvmpipe](<https://docs.mesa3d.org/drivers/llvmpipe.html>) · [Firefox's hardware video stops with SIGILL in llvmpipe on ARM64](<../graphics/mesa/llvmpipe-sigill-without-sve.md>)
- [Mesa 26.2.0](<https://docs.mesa3d.org/relnotes/26.2.0.html>) · [Discord's channel icons turn into solid squares with Mesa Zink](<../graphics/mesa/discord-icons-solid-squares.md>)

### docs.vulkan.org

- [Vulkan reference](<https://docs.vulkan.org/refpages/latest/refpages/source/VkCullModeFlagBits.html>) · [Lines and points disappear with face culling on Mali-G615](<../graphics/mali/lines-points-missing-face-culling.md>)

### documentation-service.arm.com

- [Arm erratum 3786517, page 23](<https://documentation-service.arm.com/static/6867b07546dc1e49e34b800d#page=23>) · [Lines and points disappear with face culling on Mali-G615](<../graphics/mali/lines-points-missing-face-culling.md>)

### git.kernel.org

- [1308255bbf84](<https://git.kernel.org/linus/1308255bbf8452762f89f44f7447ce137ecdbcff>) · [Data is gone after a power cut although fsync succeeded, on ext2 or on ext4 without a journal](<../linux/file-systems/fsync-loses-data-ext2-ext4-without-journal.md>)
- [266273eaf4d9](<https://git.kernel.org/linus/266273eaf4d99475f1ae57f687b3e42bc71ec6f0>) · [A btrfs drive no longer mounts after a power cut: "invalid nlink: has 2 expect no more than 1 for dir"](<../linux/file-systems/btrfs-does-not-mount-after-power-cut-moved-folder.md>)
- [5254d4181add](<https://git.kernel.org/linus/5254d4181add9dfaa5e3519edd71cc8f752b2f85>) · [An emptied file has its old size again after a power cut on btrfs, although it was synced](<../linux/file-systems/btrfs-truncated-file-returns-to-old-size-after-power-cut.md>)
- [5a2520f964c4](<https://git.kernel.org/stable/c/5a2520f964c4f324fbaeb1881914aec956bbcfc2>) · [Small files on a UDF drive lose their contents when they grow](<../linux/file-systems/udf-inline-file.md>)
- [942c6f91ab8d](<https://git.kernel.org/stable/c/942c6f91ab8d82a41650e717940b4e577173762f>) · [Gaps in exFAT files contain pieces of other files](<../linux/file-systems/exfat-writes-old-data-into-file-gaps.md>)
- [98e2fb26d1a9](<https://git.kernel.org/linus/98e2fb26d1a9eafe79f46d15d54e68e014d81d8c>) · [Gaps in exFAT files contain pieces of other files](<../linux/file-systems/exfat-writes-old-data-into-file-gaps.md>)
- [aed43f47e1ed](<https://git.kernel.org/linus/aed43f47e1edeee1454eea86006a8c09480e5ed3>) · [cp makes a copy full of zeros on an ext2 or ext3 drive](<../linux/file-systems/cp-copies-zeros-ext2-ext3-sparse-file.md>)
- [e1c26794945a](<https://git.kernel.org/stable/c/e1c26794945aea9614f3f08798efa5d37904ed8c>) · [Small files on a UDF drive lose their contents when they grow](<../linux/file-systems/udf-inline-file.md>)
- [fix itself](<https://git.kernel.org/linus/62333e480d12ab186f89fe2725b372d12f72d5eb>) · [Small files on a UDF drive lose their contents when they grow](<../linux/file-systems/udf-inline-file.md>)
- [move the fix depends on](<https://git.kernel.org/linus/97e9d759a4193eabe4d8b6ecac093aac664c16e3>) · [Small files on a UDF drive lose their contents when they grow](<../linux/file-systems/udf-inline-file.md>)

### github.com

- [A change to the ARM64 backend](<https://github.com/llvm/llvm-project/commit/9c66a383817cf059e9a1df7c3f91c7371b2ca994>) · [Programs crash in eglCreateContext on ARM64 with LLVM 22.1.2](<../graphics/mesa/arm64-llvmpipe-stack.md>)
- [a later one](<https://github.com/llvm/llvm-project/pull/176488>) · [Programs crash in eglCreateContext on ARM64 with LLVM 22.1.2](<../graphics/mesa/arm64-llvmpipe-stack.md>)
- [Apply mount options more carefully to existing mounts](<https://github.com/systemd/systemd/pull/45466>) · [A service with ProtectKernelTunables=yes can still write to /sys](<../linux/system/systemd-protectkerneltunables-leaves-sys-writable.md>)
- [places](<https://github.com/llvm/llvm-project/blob/llvmorg-22.1.5/llvm/lib/Target/AArch64/AArch64AsmPrinter.cpp#L2520>) · [Programs crash in eglCreateContext on ARM64 with LLVM 22.1.2](<../graphics/mesa/arm64-llvmpipe-stack.md>)
- [the backport](<https://github.com/llvm/llvm-project/pull/193109>) · [Programs crash in eglCreateContext on ARM64 with LLVM 22.1.2](<../graphics/mesa/arm64-llvmpipe-stack.md>)
- [two](<https://github.com/llvm/llvm-project/blob/llvmorg-22.1.5/llvm/lib/Target/AArch64/AArch64AsmPrinter.cpp#L781>) · [Programs crash in eglCreateContext on ARM64 with LLVM 22.1.2](<../graphics/mesa/arm64-llvmpipe-stack.md>)

### gitlab.freedesktop.org

- [!42222](<https://gitlab.freedesktop.org/mesa/mesa/-/merge_requests/42222>) · [Discord's channel icons turn into solid squares with Mesa Zink](<../graphics/mesa/discord-icons-solid-squares.md>)
- [745709a0](<https://gitlab.freedesktop.org/mesa/mesa/-/commit/745709a000482a4a24c91faef5c5a40bd653a863>) · [Discord's channel icons turn into solid squares with Mesa Zink](<../graphics/mesa/discord-icons-solid-squares.md>)
- [commit 0752d8b0](<https://gitlab.freedesktop.org/mesa/mesa/-/commit/0752d8b08d17>) · [WebRTC video from a canvas is stuck at 640×360 in Chrome: "driver can't handle INVALIDLINEAR!"](<../graphics/mesa/chrome-webrtc-stuck-at-360p-invalid-linear-modifier.md>)
- [commit 1c3db3e3](<https://gitlab.freedesktop.org/mesa/mesa/-/commit/1c3db3e39a7c>) · [WebRTC video from a canvas is stuck at 640×360 in Chrome: "driver can't handle INVALIDLINEAR!"](<../graphics/mesa/chrome-webrtc-stuck-at-360p-invalid-linear-modifier.md>)
- [commit d5ce03fa](<https://gitlab.freedesktop.org/mesa/mesa/-/commit/d5ce03fa2119>) · [WebRTC video from a canvas is stuck at 640×360 in Chrome: "driver can't handle INVALIDLINEAR!"](<../graphics/mesa/chrome-webrtc-stuck-at-360p-invalid-linear-modifier.md>)
- [issue 13314](<https://gitlab.freedesktop.org/mesa/mesa/-/work_items/13314>) · [Firefox's hardware video stops with SIGILL in llvmpipe on ARM64](<../graphics/mesa/llvmpipe-sigill-without-sve.md>)
- [merge request 39736](<https://gitlab.freedesktop.org/mesa/mesa/-/merge_requests/39736>) · [WebRTC video from a canvas is stuck at 640×360 in Chrome: "driver can't handle INVALIDLINEAR!"](<../graphics/mesa/chrome-webrtc-stuck-at-360p-invalid-linear-modifier.md>)
- [merge request 42116](<https://gitlab.freedesktop.org/mesa/mesa/-/merge_requests/42116>) · [WebRTC video from a canvas is stuck at 640×360 in Chrome: "driver can't handle INVALIDLINEAR!"](<../graphics/mesa/chrome-webrtc-stuck-at-360p-invalid-linear-modifier.md>)
- [the upstream fix](<https://gitlab.freedesktop.org/mesa/mesa/-/merge_requests/45130>) · [Firefox's hardware video stops with SIGILL in llvmpipe on ARM64](<../graphics/mesa/llvmpipe-sigill-without-sve.md>)

### lore.kernel.org

- [report](<https://lore.kernel.org/all/87il8nhxdm.fsf@x1.mail-host-address-is-not-set/>) · [Data is gone after a power cut although fsync succeeded, on ext2 or on ext4 without a journal](<../linux/file-systems/fsync-loses-data-ext2-ext4-without-journal.md>)
