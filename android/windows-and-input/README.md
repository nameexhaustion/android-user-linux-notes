[Field guide](../../README.md) / [Android](../README.md)

# Windows and input: keyboards, mice, captions and focus

Faults in how Android and its apps handle windows, keys and pointers.

## Keyboard

| Symptom | Devices | Fix |
|---|---|---|
| [Gboard types 7 instead of &, and capitals turn lowercase](gboard-types-7-instead-of-ampersand.md) | CPH2343 | In the app: send the character instead of the key |
| [Gboard offers no Chinese and no emoji in a terminal or remote-desktop app](keyboard-no-chinese-or-emoji-in-password-type-field.md) | TB710FU, PKM110 | In the app: ask for plain text without suggestions |
| [Space keeps repeating after a language switch in Gboard](gboard-space-repeats-after-language-switch.md) | TB336FU | In the app: save an early release until the press arrives. **Workarounds for users:** leave the screen keyboard open when switching languages |
| [Gboard deletes the wrong text or repeats a word after you move the cursor](gboard-corrects-wrong-word-after-caret-moves.md) | TB336FU, CPH2343 | In the app: limit corrections to text typed there and reset an interrupted composition |
| [On-screen typing stalls until you press a physical key](on-screen-typing-stalls-until-physical-key.md) | TB336FU | In the app: return `true` from `beginBatchEdit` when you start a batch |
| [Backspace stays held down and repeats](backspace-stays-held-and-keeps-deleting.md) | YLE-W09 | In the app: send a key's release the same way as its press. **Workarounds for users:** press the key again, or reconnect |
| [The Sogou keyboard bobs up and down while you type on a physical keyboard](sogou-keyboard-pops-up-with-physical-keyboard.md) | PKM110 | None known in the keyboard. In other apps: `FLAG_ALT_FOCUSABLE_IM` (not tried). **Workarounds for users:** try another keyboard app (not tested) |
| [A whole pane or menu turns grey after a key press](focus-highlight-greys-whole-pane.md) | TB522FU, CPH2343 | In the app: turn off the default focus highlight on the container (effect not checked) |
| [A black band shows where the soft keyboard opens or closes](black-band-when-soft-keyboard-opens-or-closes.md) | SM-X610, TB710FU | In the app: shrink after the keyboard has arrived, grow before it leaves |
| [A uinput keyboard types nothing on Android 13](virtual-uinput-keyboard-types-nothing-android-13.md) | CPH2343 | In the tool: leave out key codes 0x140–0x14f |
| [A keyboard's arrow keys act as a game controller's D-pad](keyboard-arrow-keys-act-as-gamepad-d-pad.md) | TB522FU | In the app: look at the scan code (tested with simulated devices) |
| [Ctrl+Shift+V doesn't paste while Gboard is active](gboard-takes-ctrl-shift-v-shortcut.md) | Not recorded | In the app: handle it in `dispatchKeyEventPreIme` (no test recorded). **Workarounds for users:** paste from the menu |
| [A held key keeps repeating after another app opens on the second display](held-key-repeats-after-switching-to-app-on-other-display.md) | TB522FU | In the app: release keys in `onTopResumedActivityChanged(false)` (not tested on a device). **Workarounds for users:** go back to the window |
| [An overlay stays under the soft keyboard while the app's window floats](keyboard-covers-overlay-no-ime-inset-below-floating-window.md) | TB710FU, TB336FU | In the app: read the keyboard inset from a screen-sized context (position not checked) |

## Mouse and touchpad

| Symptom | Devices | Fix |
|---|---|---|
| [A mouse's Back and Forward buttons do nothing](mouse-side-buttons-arrive-as-keys.md) | YLE-W09, TB522FU | In the app: handle them as keys |
| [A two-finger swipe selects text instead of scrolling](two-finger-swipe-selects-text.md) | TB710FU, TB522FU | In the app: read the event's classification |
| [A menu flashes open and closes when clicked with a mouse](menu-closes-on-mouse-click-hover-exit.md) | PKM110, TB710FU | In the app: ignore hover exits while a button is down |
| [Parsec's menus ignore a tap from an on-screen trackpad](zero-length-click-is-missed.md) | YLE-W09 | In the trackpad app: hold the button for 60 ms. **Workarounds for users:** use a physical mouse |
| [Remote control clicks land on the monitor, or no pointer shows there](remote-mouse-clicks-go-to-monitor.md) | SM-S731B, TB522FU | In the tool: tie its virtual mouse to a display |
| [A mouse drag lets go when the app captures the pointer](drag-stops-when-app-captures-pointer.md) | YLE-W09 | In the app: don't release the buttons on that cancel |
| [An on-screen trackpad stops when the pointer moves under it](on-screen-trackpad-stops-when-pointer-passes-under-it.md) | Not recorded | In the app: let input pass through its window while a finger is on it. **Workarounds for users:** move the trackpad to another corner |
| [Touchpad clicks are dropped now and then](mouse-clicks-missed-pointer-moves-slightly.md) | Not recorded | In the view: allow a mouse several touch slops |
| [Mouse clicks at the right edge of a scrolling list do nothing](mouse-clicks-ignored-at-right-edge-of-list.md) | Not recorded | In the app: keep buttons 48 dp from the edge, or don't let the list intercept |
| [A mouse button stays pressed after you let go outside the window](mouse-button-stays-held-after-dragging-out-of-window.md) | Not recorded | In the app: release held buttons on `ACTION_UP` (no test recorded) |
| [Clicks from a virtual mouse or a touchpad tap do nothing in one app](clicks-do-nothing-without-button-press-event.md) | TB336FU, TB522FU, TB710FU | In the app: take clicks without `ACTION_BUTTON_PRESS` (not tested on a device). **Workarounds for users:** use a real mouse |
| [An app crashes reading `mouse_reverse_vertical_scrolling` on Android 16](securityexception-reading-mouse-settings-android-16.md) | Android 16 | In the app: catch the exception and use the default |
| [A pointer drawn by the app is invisible over its video or remote screen](cursor-drawn-by-app-hidden-behind-surface-layers.md) | YLE-W09 | In the app: give the pointer its own layer |

## Touch

| Symptom | Devices | Fix |
|---|---|---|
| [The Back gesture also presses something at the edge of the app](back-gesture-also-presses-app-at-screen-edge.md) | TB522FU | In the app: hold back a finger that lands in the gesture zone (not tested) |
| [A quick swipe scrolls a terminal much too far](termux-terminal-view-fling-scrolls-too-far.md) | Any, with Termux's `TerminalView` | In the app: run the fling in pixels and reuse unchanged rows to cut CPU time |
| [Flicking again and again doesn't scroll faster, as it does in Chrome](repeated-flicks-do-not-speed-up-scrolling.md) | Any | In the app: add the old glide's starting speed to the next flick (not tried on a device) |
| [A forwarded swipe scrolls unevenly or doesn't fling](forwarded-swipe-scrolls-unevenly-or-does-not-fling.md) | Not recorded | In the app: ask for touches without batching, and send each point's time (not measured) |
| [A forwarded swipe flings backwards from the edge of the screen](swipe-flings-backwards-position-clamped-at-edge.md) | TB522FU | In the app: keep the travel past the edge, and check the direction at release |

## Windows

| Symptom | Devices | Fix |
|---|---|---|
| [A window's caption turns black](transparent-caption-turns-black.md) | TB522FU, SM-S731B, SM-X610 | In the app: on DeX, don't ask for a transparent caption. On ZUI, colour the window from its top edge (not tried) |
| [The status bar turns black when a transparent activity opens over an app](status-bar-black-under-transparent-activity.md) | TB522FU | In the app: a Material-based transparent theme with transparent bars (not run on a device) |
| [After `recreate()`, an edge-to-edge app is padded by the system bars again](recreate-brings-back-system-bar-padding-android-15.md) | TB336FU | In the app: let the content root pass the insets on. Android's source is repaired from `android-15.0.0_r2` on |
| [An empty window appears under an app's panel in desktop mode](empty-window-under-translucent-panel-desktop-mode.md) | SM-S731B, TB522FU, YLE-W09 | In the app: show the panel without an activity |
| [A window jumps to another place in DeX when its app raises it](window-jumps-when-app-raises-it-desktop-mode.md) | SM-S731B | In the app: keep its helper out of desktop windowing |
| [A window on a monitor still says it has the focus while you use the tablet](app-on-monitor-keeps-focus-while-tablet-is-used.md) | Not recorded | In the app: also check `onTopResumedActivityChanged` |
| [A blurred window background turns opaque and back by itself](window-blur-turns-off-when-device-is-hot.md) | YLE-W09 | In the app: fall back to a thicker see-through tint (not tested). **Workarounds for users:** let the device cool down |
| [An overlay that lets touches through looks faded](touch-through-overlay-looks-faded.md) | Not recorded | In the app: leave out `FLAG_NOT_TOUCHABLE` where you can |
| [Home sent to a second screen opens the launcher on the built-in screen](home-key-sent-to-monitor-acts-on-built-in-screen.md) | Not recorded | In the tool: check that the display has a launcher first |
| [The previous app flashes when a panel closes](previous-app-flashes-when-panel-closes.md) | YLE-W09 | In the app: keep the panel up until the next window has drawn |
| [An app flashes black when it opens or comes back](surfaceview-window-flashes-black-on-open.md) | TB522FU | In the app: cover the view until its first frame (not confirmed by eye) |
| [A view set to `GONE` stays visible after a Fade transition is cut short](view-stays-visible-after-interrupted-fade.md) | TB522FU | In the app: set the visibility again when the transition ends or is cancelled (not tried on the device) |
| [Overlays vanish after `adb install`, while a Play Protect dialog is open](overlays-disappear-while-play-protect-dialog-is-open.md) | TB336FU | None needed. **Workarounds for users:** answer the dialog |
| [A drag between two windows of one app is ignored or never ends](drag-between-own-windows-ignored-or-never-ends.md) | TB710FU, SM-S731B | In the app: keep the drag's state for the whole app |

## Text

| Symptom | Devices | Fix |
|---|---|---|
| [A dotted box with "OBJ" ends a shortened line](obj-box-in-ellipsized-text.md) | TB522FU | In the app: shorten the line itself (not checked on the tablet). The box is harmless |
| [A title shows only its first letters, such as "Con"](title-cut-to-first-letters-linearlayout.md) | Not recorded | In the app: use `WRAP_CONTENT` for the title |
| [A password field shows the password](password-field-shows-clear-text-setsingleline.md) | Not recorded | In the app: call `setSingleLine()` before `setInputType()` |

Quirks of one maker's system are under [devices](../../devices/README.md), such as [DeX taskbar shortcuts that open on the
phone](../../devices/samsung/samsung-dex-taskbar-shortcut-opens-on-phone.md).
