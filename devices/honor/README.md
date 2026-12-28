[Field guide](../../README.md) / [Devices](../README.md)

# Honor

| Model | Page |
|---|---|
| ▤ MagicPad 4, YLE-W09 | [All known problems of this tablet](honor-yle-w09.md) |
| 📱 Magic8 Pro Air, LDY-AN00 | [All known problems of this phone](honor-ldy-an00.md) |

## Quirks

**Apps and speed**

- [An app freezes, or an install stalls, although Android says the app is running](honor-magicos-freezes-running-app.md) · both models
- [Benchmarks and builds run at about half speed because the prime cores are parked](honor-yle-w09-parks-prime-cores.md) · YLE-W09
- [The CPU is held near its lowest clocks at 41–43 °C, well below critical heat](honor-yle-w09-near-lowest-clocks-at-non-critical-heat.md) · YLE-W09
- [Chrome in a Linux environment gets lower clocks than Android's Chrome](honor-chrome-clock-limits.md) · LDY-AN00
- [ADPF hints moved two compositors to slower cores on MagicOS 11](honor-ldy-an00-adpf-hints-move-threads-to-slower-cores.md) · [How a silent shell session hid the change](honor-ldy-an00-adpf-hints-move-threads-to-slower-cores.md#how-another-hint-session-can-hide-the-change) · LDY-AN00

**Windows and screen**

- [Claude Desktop shows coloured specks and blocks instead of letters](honor-ldy-an00-claude-desktop-blocks-and-specks.md) · LDY-AN00
- [Parts of Blender's window are black because the window uses 10-bit colour](honor-yle-w09-ten-bit-window-black.md) · YLE-W09
- [Resizing a floating window shows the lock screen after a display density change](honor-yle-w09-resizing-window-locks-screen.md) · YLE-W09
- [A density override cuts off the dock and pushes apps up](honor-yle-w09-density-override-clips-dock.md) · YLE-W09
- [An app's own maximize button does nothing in a floating window](honor-magicos-app-maximize-button-does-nothing.md) · both models
- [Black strips appear in a Linux window after Maximize](honor-magicos-refused-maximize-black-strips.md) · YLE-W09
- [An activity opened from a floating window floats too](honor-magicos-task-from-floating-window-floats.md) · both models
- [A third floating window makes the oldest one disappear](honor-magicos-third-floating-window-hides-oldest.md) · YLE-W09
- [A maximized see-through window has no title bar in PC mode](honor-magicos-see-through-window-no-title-bar.md) · YLE-W09
- [The split-screen handle covers the top of an app](honor-magicos-split-screen-handle-covers-app.md) · YLE-W09
- [A mouse pointer stays on the screen after a virtual mouse is removed](honor-yle-w09-leftover-mouse-pointer.md) · YLE-W09
- [The fastest flick scrolls less far: the top fling speed is 6000 dp/s](honor-magicos-lower-top-fling-speed.md) · YLE-W09
- [The screen runs at 60 Hz although Android accepted an app's request for 120 Hz](honor-yle-w09-refresh-rate-requests.md) · YLE-W09

**Monitors and screen mirrors**

- [Connecting a monitor over USB-C to HDMI restarts Android](honor-yle-w09-monitor-restarts-android.md) · YLE-W09
- [A USB-C monitor flashes black when the refresh rate changes or the camera opens](honor-magicos-switches-monitor-refresh-rate.md) · YLE-W09
- [A dialog or app window has tiny contents on a monitor](honor-magicos-tiny-dialog-on-monitor.md) · YLE-W09
- [An app can't tell PC mode, Mirror and Extend apart](honor-magicos-detect-pc-and-projection-mode.md) · both models
- [The whole mirror goes black while an app shows a protected window](honor-magicos-secure-window-blacks-out-mirror.md) · YLE-W09
- [A window disappears from a mirror while you resize it](honor-magicos-resized-window-missing-from-mirror.md) · YLE-W09
- [Video on a monitor keeps its normal colours under a night-light tint](honor-magicos-monitor-video-ignores-tint.md) · YLE-W09
- [The first frames of a mirror have wrong colours while the screen is tinted](honor-magicos-first-captured-frames-tinted.md) · YLE-W09

**Keyboard**

- [Ctrl+Shift+V doesn't paste with the Smart Touch Keyboard](honor-smart-touch-keyboard-drops-ctrl-shift-v.md) · YLE-W09

**Hotspot and memory**

- [Nothing can see the phone's 5 GHz hotspot for the first minute](honor-5-ghz-hotspot-takes-a-minute-to-appear.md) · LDY-AN00
- [An app shows 32 GB of memory on a 16 GB phone](honor-ram-shown-as-32-gb.md) · LDY-AN00

**adb and installing apps**

- [An app's log lines never appear in logcat](honor-logcat-drops-app-log-lines.md) · both models
- [`adb install` hangs until you confirm two prompts](honor-adb-install-hangs-until-confirmed.md) · LDY-AN00
- [An APK is refused for its signature although the app was uninstalled](honor-app-twin-keeps-old-signature.md) · LDY-AN00
- [The switch against expiring adb authorisations is missing](honor-magicos-no-switch-for-adb-authorisation-timeout.md) · YLE-W09
