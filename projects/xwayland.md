[Field guide](../README.md) / [Projects](README.md)

# Xwayland and window managers: known faults

X11 programs, with xp's compositor as the window manager. xp carries no patch for it.

## Met in X11 programs

| Symptom | Devices | Fix |
|---|---|---|
| [An X11 Chromium or Electron window is frozen and takes no input after it is shown again](../linux/x11-and-wayland/x11-electron-window-frozen-net-wm-state-hidden.md) | TB522FU | In the compositor: clear `_NET_WM_STATE_HIDDEN` for X11 windows too. **Workarounds for users:** focus another window, then go back |
| [An Electron app under Xwayland keeps using the CPU while its window is hidden](../linux/x11-and-wayland/electron-x11-app-keeps-drawing-while-hidden.md) | YLE-W09, CPH2343 | In the compositor: report about 15 Hz to Xwayland while no window shows. **Workarounds for users:** start the app on Wayland |
| [Xwayland copies every frame while a program owns the compositor selection](../linux/x11-and-wayland/xwayland-copies-frames-compositor-selection-owned.md) | YLE-W09 | None recommended: giving up the selection saves CPU but may cost transparency |
| [X11 apps are oversized](../linux/x11-and-wayland/x11-apps-oversized.md) | TB522FU, TB710FU | In the window manager: publish the scale without `GDK_SCALE`. **Workarounds for users:** remove `GDK_SCALE`, or restart the app on the monitor |
| [Clicks in X11 apps land above and to the left of the pointer](../linux/x11-and-wayland/xwayland-clicks-land-off-target.md) | YLE-W09 | In the compositor: report a large enough output. **Workarounds for users:** try a smaller window |
| [Xwayland exits right after it reports its display number](../linux/x11-and-wayland/xwayland-exits-when-displayfd-pipe-closes.md) | Not recorded | In the program that starts it: read up to the line break before you close the `-displayfd` pipe, or keep it open |
| [X11 apps can't open display `:0` on Android](../linux/x11-and-wayland/x11-apps-cannot-open-display-0-on-android.md) | TB522FU | In the environment: answer "connection refused". **Workarounds for users:** run the X server on another number, such as `:7` |
| [An X11 Electron window stays shrunk after moving to a monitor](../linux/apps/electron-x11-window-shrunk-after-monitor-change.md) | TB522FU | In the window manager: rescale the size limits. **Workarounds for users:** make the window wider |
| [Unicode characters are swapped in X11 apps](../linux/x11-and-wayland/typed-characters-replaced-in-x11-apps-xwayland.md) | Not recorded | In the tool or compositor: wait before you reuse a spare key |
| [Ctrl+V pastes nothing in X11 apps](../linux/x11-and-wayland/paste-does-nothing-x11-clipboard-bridge-refuses-targets.md) | TB522FU | In the clipboard bridge: ignore older ownership notices (not tested on the tablet). **Workarounds for users:** copy again |
| [Tapping a button does nothing in X11 apps](../linux/x11-and-wayland/finger-taps-do-not-click-x11-apps-xwayland.md) | CPH2343 | In the compositor: don't send `leave` to Xwayland when the finger lifts |
