---
devices: [PKM110, TB710FU]
component: Android mouse events, ACTION_HOVER_EXIT before a button press
status: workaround-tested
---

# A menu flashes open and closes when clicked with a real mouse

📱 OPPO PKM110 · Android 16<br>
▤ Lenovo TB710FU · Android 16

- **Symptom:** in an app that forwards mouse input to another program, such as a remote desktop or a Linux
  display, a menu opens and vanishes at once. Clicking one of its items does nothing.
- **Cause:** as a button goes down, Android first tells the view that the pointer stopped hovering. The app
  passed that on as "the pointer left the window", so the menu closed before the click arrived.
- **Fix:** in the app: ignore a hover exit that comes with a button held down.

![Eight numbered frames of a click on a browser menu. Before the fix the menu opens in frame 2, is gone in frame 3 when clicked, and nothing happens. After it, the menu stays open, the item is pressed and a new tab opens.](assets/menu-closes-on-click.svg)

*Illustration. The browser and the frames are invented. How long the menu stayed visible was not recorded.*

## What to do

In the view that forwards the mouse:

1. On `ACTION_HOVER_EXIT`, check `getButtonState()`. If a button is down, don't report that the pointer left.
2. Send `ACTION_BUTTON_PRESS` and `ACTION_BUTTON_RELEASE` with the position they carry. Don't rely on an
   earlier hover event to have set it.
3. Treat `ACTION_DOWN` and `ACTION_UP` as mouse events when `getToolType(0)` is `TOOL_TYPE_MOUSE`, whatever
   their source says. The TB710FU sends a mouse's down and up from a touchscreen source. Taken as a tap, they
   are a second click, which also closed menus.

A tap on a touchpad is different: its hover exit has no button. Wait briefly for `ACTION_DOWN` before you
report that the pointer left. 100 ms worked on the TB710FU.

## How to check

Log the action, button state, source and tool type of each event, then click once. With a real mouse the order
was:

| Event | Button state |
|---|---|
| `ACTION_HOVER_EXIT` | already down |
| `ACTION_BUTTON_PRESS` | down |
| `ACTION_DOWN` and `ACTION_UP` | can arrive only after the release |

`adb shell input mouse tap` doesn't test this, because it sends a down without any button.

## Tested on

- Chrome for Linux in xp. After the change its tab-search list and a
  page's context menu opened, stayed open and took clicks on the PKM110, with a simulated mouse.
- The touchscreen source was seen only on the TB710FU. No separate test of that change was recorded.

## References

- AOSP: [InputDispatcher.cpp](https://android.googlesource.com/platform/frameworks/native/+/refs/heads/android16-release/services/inputflinger/dispatcher/InputDispatcher.cpp) ends hovering on every button press and calls it
  "compatibility behaviour".

**Also searched as:** `SOURCE_TOUCHSCREEN` · dropdown · menu flickers
