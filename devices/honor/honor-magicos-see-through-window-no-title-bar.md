---
devices: [YLE-W09]
component: "MagicOS PC mode, title bar of a full-screen window with a translucent activity"
status: observed
---

# A maximized see-through window has no title bar on Honor's MagicOS, so it can't be restored or closed

▤ Honor YLE-W09 · Android 16 (MagicOS 10), PC mode

- **Symptom:** an app with a see-through background is maximized. The bar with restore, minimize and close doesn't
  appear, neither when the mouse is at the top edge nor after a swipe down from it.
- **Cause:** probably that MagicOS takes a full-screen app whose only activity is translucent for a dialog, and dialogs
  get no title bar. The bar came back when the app was made opaque.
- **Fix:** in the app: make the activity opaque while it is maximized, and see-through again when it floats. Built, not
  tested on the tablet.
  - **Workarounds for users:** turn off transparency in the app.

![A maximized terminal with the mouse pointer at the top edge, twice. The see-through one shows no title bar. The opaque one shows a bar with minimize, restore and close.](assets/no-title-bar-see-through.svg)

*Illustration. The terminal and the look of the title bar are invented.*

## What to do

1. When the window becomes maximized in PC mode, call `Activity.setTranslucent(false)`, and `true` when it floats
   again (Android 11 and later).
2. To keep some of the look, add `FLAG_SHOW_WALLPAPER` to the window while it is maximized. The wallpaper then shows
   through, but other windows don't.
3. Check again on every configuration change, and when the setting `is_hn_desktop_mode` changes. Changing between
   tablet mode and PC mode leaves a maximized window as it is, so no multi-window callback comes. See
   [how to detect PC mode](honor-magicos-detect-pc-and-projection-mode.md).

**A restore button of your own** needs care. Android undoes a maximize only if the app itself asked for it, and in this
terminal a new floating window, started from the maximized one, opened in full screen as well. In another app, a new task in
floating windowing mode with the old bounds did restore the window, also after the square button:
[how to do it](honor-magicos-app-maximize-button-does-nothing.md#what-to-do). That wasn't tried with a see-through activity.

## How to check

Switch the app between its see-through and its opaque theme while it is maximized, and move the mouse to the top edge
each time.

## Tested on

- One terminal app on the YLE-W09, on 21 October 2026.
- Whether the bar also returns when the app turns opaque without being restarted wasn't tested.

**Also searched as:** caption · windowIsTranslucent
