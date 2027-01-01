[Field guide](../../README.md) / [Linux](../README.md)

# X11 and Wayland: scale, input and compositors

Faults between programs and the display server, on X11, Xwayland and Wayland.

## Programs, scale and clicks

| Symptom | Devices | Fix |
|---|---|---|
| [X11 apps can't open display `:0` on Android](x11-apps-cannot-open-display-0-on-android.md) | TB522FU | In the environment: answer "connection refused". **Workarounds for users:** run the X server on another number, such as `:7` |
| [X11 apps are oversized](x11-apps-oversized.md) | TB522FU, TB710FU | In the window manager: publish the scale without `GDK_SCALE`. **Workarounds for users:** remove `GDK_SCALE`, or restart the app on the monitor |
| [Clicks in X11 apps land above and to the left of the pointer](xwayland-clicks-land-off-target.md) | YLE-W09 | In the compositor: report a large enough output. **Workarounds for users:** try a smaller window |
| [Xwayland exits right after it reports its display number](xwayland-exits-when-displayfd-pipe-closes.md) | Not recorded | In the program that starts it: read up to the line break before you close the `-displayfd` pipe, or keep it open |
| [A Flatpak app's window has only a close button](gtk-flatpak-window-only-close-button.md) | TB336FU | In the script or launcher: set `DBUS_SESSION_BUS_ADDRESS` |
| [GTK3 apps ignore the compositor's keymap](gtk3-ignores-compositor-keymap-before-linux-6-7.md) | CPH2343 | In the compositor: seal only the keymap's size. **Workarounds for users:** use Linux 6.7 or later |

## Compositors: frames and buffers

| Symptom | Devices | Fix |
|---|---|---|
| [Chrome and Electron drop up to half their frames](chrome-electron-drop-frames-buffer-released-late.md) | TB522FU, TB710FU | For Chromium clients, import the display's release fence into the dma-buf and release the buffer at once |
| [Chrome's frames arrive one refresh late](chrome-frames-one-refresh-late-presentation-times.md) | TB710FU | In the compositor: move the reported presentation times to just before the deadline |
| [VS Code or Discord is blurry with black strips on one monitor](electron-blurry-black-strips-scale-below-one.md) | Not recorded | In the compositor: never send a scale below 1. **Workarounds for users:** choose a larger display size |
| [Firefox plays 30 fps video at about 20 fps](firefox-video-20-fps-frame-callback-clock.md) | TB710FU | In the compositor: send `CLOCK_MONOTONIC` times in frame callbacks |
| [Browser video stutters on a compositor with its own frame timer](video-uneven-frame-callbacks-not-on-vsync.md) | TB710FU | In the compositor: follow the screen's refresh, and offer `wp_presentation` |
| [A compositor uses a whole CPU core while a GTK 3 app is open](gtk3-busy-loop-kde-decoration-request.md) | Not recorded | In the compositor: don't answer a request for a mode you refuse |
| [An Electron app under Xwayland keeps using the CPU while its window is hidden](electron-x11-app-keeps-drawing-while-hidden.md) | YLE-W09, CPH2343 | In the compositor: report about 15 Hz to Xwayland while no window shows. **Workarounds for users:** start the app on Wayland |
| [Xwayland copies every frame while a program owns the compositor selection](xwayland-copies-frames-compositor-selection-owned.md) | YLE-W09 | None recommended: giving up the selection saves CPU but may cost transparency |
| [Chrome keeps the screen in HDR mode, or uses twice the GPU time](chrome-hdr-mode-fp16-every-window.md) | TB710FU | In the compositor: prefer plain SDR until HDR content plays. **Workarounds for users:** `--disable-features=WaylandWpColorManagerV1` |

## Compositors: windows and dialogs

| Symptom | Devices | Fix |
|---|---|---|
| [A page's fullscreen button does nothing in Chrome](chrome-wayland-page-fullscreen-does-nothing.md) | PKM110 | In the compositor: list `fullscreen` in `wm_capabilities` |
| [An Electron app looks frozen and its file chooser is a separate window](file-chooser-opens-as-separate-window-xdg-foreign.md) | Not recorded | In the compositor: implement xdg-foreign v1 and v2. **Workarounds for users:** find the chooser and close it |
| [An X11 Chromium or Electron window is frozen and takes no input after it is shown again](x11-electron-window-frozen-net-wm-state-hidden.md) | TB522FU | In the compositor: clear `_NET_WM_STATE_HIDDEN` for X11 windows too. **Workarounds for users:** focus another window, then go back |
| [The file picker stays dark after a switch to light](gtk-file-picker-stays-dark-after-switch-to-light.md) | Not recorded | In the theme switch: name the dark theme, don't set GTK's dark preference (not tested). **Workarounds for users:** restart the picker's process (not tried) |
| [A GTK dialog is a dot or much too tall](gtk-dialog-tiny-or-too-tall-first-configure.md) | Not recorded | In the compositor: send 0×0 first, and decide at the first buffer |
| [Qt dialogs have no title bar or close button](qt-dialog-without-title-bar-xdg-decoration.md) | Not recorded | In the compositor: answer client-side decorations for dialogs |
| [LibreOffice's "Document in Use" dialog is hidden behind an empty start window](libreoffice-document-in-use-dialog-hidden.md) | PKM110 | In the compositor: move the dialog onto the window that appears after it |
| [SDL2 programs stop with "The video driver did not add any displays"](sdl2-video-driver-did-not-add-any-displays.md) | TB710FU | In the compositor: send `wl_output.done` after the xdg-output events |
| [An X11 program takes no typing after its dialog closes](no-keyboard-input-after-x11-dialog-closes.md) | PKM110 | In the window manager: give the focus back to the active window |
| [Chrome's "is sharing your screen" bar fills the screen, and Hide does nothing](chrome-sharing-bar-full-screen-window.md) | Not recorded | In the compositor: show it as a dialog, and honour `set_minimized` |

## Compositors: drag, clipboard, text and touch

| Symptom | Devices | Fix |
|---|---|---|
| [Firefox closes when a tab is dragged to another window](firefox-crashes-dragging-tab-invalid-finish.md) | Not recorded | In the compositor: send a drag only to the client's newest data device |
| [Text copied in a GTK 3 app is lost ("Broken pipe")](gtk3-copied-text-lost-broken-pipe.md) | Not recorded | In the compositor or clipboard bridge: keep the running read if the source is the same |
| [Emoji typed through a virtual keyboard show as boxes in Chrome](emoji-typed-as-keys-show-boxes-in-chrome.md) | Not recorded | In the compositor: send them with text-input-v3 (not checked in Chrome) |
| [An app quits when a long text is typed into it](long-paste-disconnects-wayland-app.md) | Not recorded | In the compositor: raise the buffer limit and pace the text |
| [Unicode characters are swapped in X11 apps](typed-characters-replaced-in-x11-apps-xwayland.md) | Not recorded | In the tool or compositor: wait before you reuse a spare key |
| [Ctrl+V pastes nothing in X11 apps](paste-does-nothing-x11-clipboard-bridge-refuses-targets.md) | TB522FU | In the clipboard bridge: ignore older ownership notices (not tested on the tablet). **Workarounds for users:** copy again |
| [Tapping a button does nothing in X11 apps](finger-taps-do-not-click-x11-apps-xwayland.md) | CPH2343 | In the compositor: don't send `leave` to Xwayland when the finger lifts |
| [LibreOffice drops double letters that a tool types](libreoffice-double-letters-typed-once-x11.md) | TB710FU | In the tool: pause 20 ms before the same key. **Workarounds for users:** use LibreOffice's GTK 3 interface |
