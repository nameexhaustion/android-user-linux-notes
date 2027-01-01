[Field guide](../../README.md) / [Devices](../README.md)

# OPPO

| Model | Findings |
|---|---|
| 📱 [Reno13, PKM110](oppo-pkm110.md) | All known problems of this phone |
| 📱 [Reno8 Lite 5G, CPH2343](oppo-cph2343.md) | All known problems of this phone |

## ColorOS quirks

**Apps and windows**

- [A long CPU-heavy program ends with only "Killed"](oppo-coloros-kills-cpu-heavy-work-when-warm.md) · PKM110
- [An app drops to 60 Hz while it is animating](oppo-coloros-caps-animating-app-at-60-hz.md) · PKM110
- [The refresh rate callback reports 90 Hz while the panel runs at 60 Hz](oppo-coloros-refresh-rate-callback-misses-changes.md) · PKM110
- [A window disappears when it is restored to a floating window](oppo-coloros-13-restored-window-is-invisible.md) · CPH2343
- [The status bar is black with unreadable dark icons](oppo-android-13-black-status-bar-native-layer.md) · CPH2343

**Connections and adb**

- [Wireless debugging disconnects when the phone is locked](oppo-wireless-debugging-stops-when-locked.md) · CPH2343
- [adb can't grant permissions, and installs wait for a tap on the phone](oppo-coloros-adb-installs-and-permissions.md) · both models
- [A 5 GHz Wi-Fi network that other devices see doesn't show up](oppo-pkm110-misses-5-ghz-networks.md) · PKM110
- [`grep -m 1 -A` prints only the match, without the lines after it](oppo-android-13-grep-m1-drops-context-lines.md) · CPH2343
