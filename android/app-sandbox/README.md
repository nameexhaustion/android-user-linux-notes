[Field guide](../../README.md) / [Android](../README.md)

# The app sandbox: Linux programs inside an Android app

What Android refuses or does to programs that an app starts: signals, error numbers, and apps that end in the background.
The pages are for people who use or develop terminals, containers, remote desktops and similar apps. The *host app* is the
Android app that starts the Linux programs.

## Programs are killed or crash

| Symptom | Devices | Fix |
|---|---|---|
| [Programs die with SIGKILL and leave no crash dump](processes-killed-sigkill-phantom-process-limit.md) | PKM110 | In the app: on Android 14 and later, ask the user to turn off the limit of 32 child processes in Developer options. On 12L and 13, write the setting. **Workarounds for users:** turn it off with a developer option or one adb command |
| ["Bad system call" (SIGSYS)](programs-die-with-sigsys-bad-system-call.md) | CPH2343, TB336FU, TB710FU | In an app that hosts Linux programs: catch the signal and return `ENOSYS`. In your own code: use the older call |
| [systemd kills journald or logind with "Watchdog timeout" after the app was in the background](systemd-watchdog-timeout-after-app-was-frozen.md) | TB336FU | In the host app: start systemd with `--service-watchdogs=no`. **Workarounds for users:** turn the watchdogs off with one command |
| [Firefox's tabs crash in a loop, `EACCES` on a memfd](firefox-tabs-crash-memfd-reopen-eacces.md) | TB710FU, TB522FU | In the host app: answer with a duplicate descriptor |
| [Chrome's GPU process exits, or Firefox loses WebGL, once `libpci3` is installed](chrome-gpu-process-exits-libpci-installed.md) | PKM110, CPH2343 | In the host app: show an empty PCI directory. **Workarounds for users:** remove `libpci3` if nothing needs it |
| [An app is killed with "DEPENDENCY DIED"](app-killed-when-content-provider-crashes.md) | YLE-W09 | In the app: use an unstable provider client (not tested) |
| [Dozens of apps are killed within seconds overnight](apps-killed-overnight-during-backup.md) | TB710FU | In the app: opt out of cloud backup (not confirmed) |
| [An app with Termux's terminal library kills itself when it closes a session](closing-termux-session-kills-own-app.md) | Not recorded | In the app: check that the session's pid is above 0 before you signal it |
| [Programs started over adb die when Wireless debugging turns off](programs-started-over-adb-die-with-wireless-debugging.md) | YLE-W09 | None known. **Workarounds for users:** leave it on, and restart the helper after a reconnect |
| [Programs started with `run-as` survive an app update and keep their ports](processes-started-with-run-as-hidden-and-keep-ports.md) | PKM110 | In test scripts: stop them before you reinstall. In the app: ask with `kill(pid, 0)` |
| [Every `podman` command hangs after the app was killed](podman-hangs-after-app-was-killed-stale-locks.md) | PKM110 | In the host app: empty `/run` and `/dev/shm` at each start. **Workarounds for users:** delete Podman's lock file |
| [Android 17 kills an app together with every program it started](app-and-child-processes-killed-memory-limiter-android-17.md) | Not recorded | In the app: give each heavy program tree its own Android process (tested on an emulator; may not help with the newer version of the limiter). **Workarounds for users:** `am memory-limiter ignore <uid>` over adb (not tried) |

## The app leaves the screen, or a prompt hides

| Symptom | Devices | Fix |
|---|---|---|
| [Long background work stops when the app leaves the screen](background-delete-stops-when-app-leaves-screen.md) | Not recorded | In the app: a job that can resume, or a foreground service. **Workarounds for users:** keep the app on the screen |
| [A permission or fingerprint prompt hides behind the app's own window](permission-or-fingerprint-prompt-hidden-behind-app-window.md) | TB710FU, PKM110, CPH2343 | In the app: start it from the visible Activity, and bring it back. **Workarounds for users:** look for it in recent apps (not tested) |

## Calls that fail

| Symptom | Devices | Fix |
|---|---|---|
| [`docker build`, `sudo`, `runc` or `sshd` says "Permission denied" (EACCES)](permission-denied-where-linux-programs-expect-unsupported.md) | TB336FU, PKM110, CPH2343, TB710FU, YLE-W09 | In the host app: return the error the program expects |
| [Terminal programs don't recognise their terminal with glibc 2.42 or later](terminal-programs-fail-glibc-2-42-tcgets2.md) | CPH2343 | In the host app: translate the call. **Workarounds for users:** use glibc 2.41 or older (not tried) |
| [Wine says "noexec filesystem?" at start](wine-noexec-filesystem-mprotect-eacces.md) | PKM110, YLE-W09 | In Wine or the host app: keep the code in anonymous memory |
| ["Failed to close file descriptor for child process"](close-range-einval-glib-cannot-start-programs.md) | CPH2343 | In the host app: turn `EINVAL` into `ENOSYS` |
| [`epoll_wait` returns `EINTR` without a signal](epoll-wait-eintr-after-app-was-frozen.md) | PKM110 | In the program: call it again |
| ["Broken pipe" errors, and files only their owner can read, in programs an app started](linux-programs-from-android-app-ignore-sigpipe.md) | CPH2343 | In the app: reset signals, signal mask and umask before `exec()` |
| [Docker, Podman, Flatpak, `bwrap`, `sshfs` or an AppImage fails: no namespaces, mounts or FUSE](containers-flatpak-fail-no-namespaces-mount-fuse.md) | TB710FU, PKM110, CPH2343 | In the app that runs the Linux programs: emulate them. **Workarounds for users:** unpack an AppImage, and copy with `sftp` instead of `sshfs` |
| [Chrome or an Electron app stops with "No usable sandbox!"](chrome-electron-no-usable-sandbox.md) | CPH2343, TB710FU | In the host app: emulate the namespaces and filters Chrome needs. **Workarounds for users:** `--no-sandbox`, only for pages you trust |
| [`/sys/class` can't be listed, though known paths inside open](sys-class-cannot-be-listed-children-readable.md) | YLE-W09 | In the program: open the paths you know |
| [Landlock is missing on most Android kernels, even with Android 17](landlock-enosys-on-android-kernels.md) | CPH2343, TB336FU, TB710FU, PKM110, SM-S731B, YLE-W09 | In the program: ask the kernel at run time and have a second way |
| [`onTrimMemory` no longer reports low memory from Android 14 on](ontrimmemory-running-low-never-called-android-14.md) | Not recorded | In the app: check the free memory yourself |
| [OpenCL: `libOpenCL.so` is "not accessible for the namespace"](opencl-library-not-accessible-for-namespace.md) | YLE-W09, LDY-AN00, PKM110, SM-X610, TB336FU, CPH2343 | In the native program: load it with `android_load_sphal_library()`. In an app: declare it with `<uses-native-library>` |

## Network

| Symptom | Devices | Fix |
|---|---|---|
| [WebRTC calls find no ICE candidates, and no network interfaces are listed](chrome-webrtc-no-ice-candidates-netlink-refused.md) | TB710FU | In the host app: answer the refused requests |
| [Programs don't notice network changes](network-change-events-never-arrive-netlink.md) | YLE-W09 | In the app: listen through Android and pass changes on |
| ["Connection refused" on 127.0.0.1 for a server bound to `getLoopbackAddress()`](connection-refused-127-0-0-1-getloopbackaddress-ipv6.md) | TB522FU, CPH2343 | In the app: name 127.0.0.1 yourself |
| [A socket's read timeout returns 0 bytes instead of an exception](socket-read-timeout-returns-zero-bytes.md) | TB522FU, YLE-W09 | In the app: treat 0 as a timeout (not tested on a device) |
| [Scanning local ports is slow](port-scan-slow-bionic-connect-netd.md) | YLE-W09 | In the app: call `connect` directly, for loopback only |
| [A local socket server stops accepting connections later on](local-server-socket-stops-accepting-localsocket-collected.md) | Not recorded | In the app: keep a reference to the `LocalSocket` |
| [`ss`, `netstat` and `lsof -i` list no ports](ss-netstat-lsof-show-no-sockets.md) | CPH2343, YLE-W09, TB336FU | In an app that hosts Linux programs: supply the lists. **Workarounds for users:** run `netstat` over adb |
| [`wg-quick`, OpenVPN or `tailscaled` can't create `tun0`](linux-vpn-client-cannot-create-tun0.md) | PKM110 | In an app that hosts Linux programs: use `VpnService`. **Workarounds for users:** use the VPN's Android app |
| [A server in an app can't be reached after a restart until the first unlock](server-unreachable-after-restart-until-unlock.md) | YLE-W09, CPH2343 | In the app: start it with Direct Boot. **Workarounds for users:** leave Wi-Fi on when you restart |

## Storage

| Symptom | Devices | Fix |
|---|---|---|
| ["Clear storage" deletes a whole Linux installation](clear-storage-deletes-linux-install.md) | Not recorded | In the app: offer a "Manage space" screen. **Workarounds for users:** use "Clear cache" |

**Also known in Android:**

- A method to stop programs run by other apps

The details are left out on purpose. If you work on it, open an issue here to ask for
them, and don't post a trigger in it.

Seen on one maker's devices only: [a long CPU-heavy program ends with "Killed" on an OPPO
phone](../../devices/oppo/oppo-coloros-kills-cpu-heavy-work-when-warm.md), and [an app freezes on Honor's
MagicOS](../../devices/honor/honor-magicos-freezes-running-app.md).
