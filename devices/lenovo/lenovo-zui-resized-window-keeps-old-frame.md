---
devices: [TB522FU]
component: ZUI Desk mode, resizing a window from its app
status: workaround-tested
---

# A window that resizes itself keeps a large rectangle and shadow at its old size in ZUI's Desk mode

▤ Lenovo TB522FU · Android 17 (ZUXOS 2.5.10)

- **Symptom:** an app makes its own floating window smaller. Its content shrinks, but an opaque rectangle with a shadow stays
  behind it, as large as the window was.
- **Cause:** unknown. Android accepts the new size, but the system's own layer around the window keeps the old place and size.
- **Fix:** in the app: on ZUI's Desk mode, don't resize an open window. Open it at its final size.
  - **Workarounds for users:** drag the window by its title bar. The frame then jumps to the right size.

![A small window on a tablet's desktop, twice. On the left it sits in the corner of a large blank rectangle with a shadow. On the right only the small window is there.](assets/old-frame-stays.svg)

*Drawn from measured sizes: an old frame of 2560×1920 pixels and a window of 420×358 on a 3840×2560 screen. The place
of the frame, the contents and the colours are invented.*

## What to do

1. Work out the size before you start the activity, and pass it with `ActivityOptions.setLaunchBounds`.
2. If the size is known only later, keep the window as it opened and centre the content in it.
3. Remember the size the window had when it closed, and open it with that size next time. xp does this.

None of these made a resize look right: turning off the activity's animation, naming the current display in the request, or
marking the start as one from a desktop.

## How to check

After the resize, compare two places:

- the task's bounds in `adb shell dumpsys activity activities`;
- the task's layer in `adb shell dumpsys SurfaceFlinger`.

With this fault the first has the new size and the second the old one. The app can't notice it, because Android reports the
new size to it.

## Details

| | New bounds in Android | What stayed on the screen |
|---|---|---|
| A window of xp | 420 × 358, centred | 2560 × 1920, with the title bar cut to the new width. The content was small, but at the old corner |
| A separate test app | (870, 479) to (2970, 2029) | (640, 294) to (3200, 2214) |

The second row shows that it isn't limited to very small windows. Dragging the title bar corrected the frame without a new
picture from the app.

With Desk mode off, ZUI [ignores the size an app asks for](lenovo-zui-floating-window-ignores-requested-size.md).

## Tested on

- The tablet's own screen in Desk mode, on 26 November 2026. A monitor wasn't checked for this fault.
- Opened at the remembered size, 420 × 358 and later 2140 × 1920, the window and its frame matched from the start.
- A resize by hand, at the window's edge, was fine.

**Also searched as:** in-place resize · stale frame · task layer · desktop mode
