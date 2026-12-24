---
devices: [TB522FU]
component: ZUI Desk mode, system bars
status: observed
---

# The status bar and taskbar stay on top of a full-screen overlay in Lenovo's Desk mode

▤ Lenovo TB522FU · Android 17 (ZUXOS 2.5.10)

- **Symptom:** an app that should cover the whole screen, for example to black it out, leaves the status bar
  and the taskbar visible.
- **Cause:** in Desk mode, ZUI forces both bars to show and places them above every app's overlay. The app's
  request to hide them has no effect.
- **Fix:** in the app: use a normal window instead of an overlay, and ask the user to press the **⤢** button in
  its title bar. Blacking out the screen this way was built but not tried on the tablet.
  - **Workarounds for users:** if the app runs in a window, press **⤢** in its title bar.

![Two tablet screens that should be black. In Desk mode the clock, the status icons and the taskbar stay visible. As intended, the whole screen is black.](assets/zui-desk-bars-over-overlay.svg)

*Drawn from measured values: the taskbar is 150 of 2560 pixels high. The icons and the bar's colour are invented.
The right side shows the intended result, which was not checked with a black window.*

## What to do

For app developers:

1. In Desk mode, show the content in an activity's window, not in a `TYPE_APPLICATION_OVERLAY` window.
2. Tell the user to press ⤢ in the title bar.
3. Watch the window insets to learn when both bars are gone.

These don't help in Desk mode:

- `hide(WindowInsets.Type.systemBars())` on the overlay.
- Starting the activity in full screen. ZUI turns it into a floating window as large as the screen, with the
  title bar, status bar and taskbar still showing.
- `Activity.requestFullscreenMode`. ZUI's code refuses it in Desk mode.

## How to check

In `adb shell dumpsys window`, look for `mForciblyShowingTypes`. In the affected case it listed `statusBars`
and `navigationBars` for display 0.

## Details

| Window | Layer |
|---|---:|
| Taskbar (`TYPE_NAVIGATION_BAR`, from ZUI's launcher) | 241000 |
| Status bar | 151000 |
| App overlays | 111000 |
| App windows | 21000 |

In ZUI's code, the ⤢ button gives the window the size of the display in an immersive transition, and the
system then hides the bars by itself. The size alone isn't enough, because a window started at full size kept
them. What else the button sets was not traced.

## Tested on

- The bars over the overlay: seen on the tablet, and in a screenshot and window dump of the tablet's own screen.
- ⤢ was seen to fill the display and hide the taskbar. That it also hides the status bar comes from ZUI's
  code. An app that blacks out the screen this way was built but not tried on the tablet.
- Desk mode on a monitor was not checked for this fault.

**Also searched as:** WindowInsetsController · black screen · PC mode
