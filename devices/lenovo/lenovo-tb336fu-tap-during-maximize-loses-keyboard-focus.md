---
devices: [TB336FU]
component: ZUI's resize animation
status: reproduced
---

# No key works after you tap a window while it maximizes on the Lenovo TB336FU

▤ Lenovo TB336FU · Android 15 (ZUI 17)

- **Symptom:** you maximize a floating window and tap inside it while it is still growing. Afterwards the keyboard
  does nothing. The next key can bring up "isn't responding" for the app.
- **Cause:** ZUI puts a layer of its own over the window during the animation. The tap gives it the keyboard focus,
  and it disappears without giving the focus back.
- **Fix:** none known.
  - **Workarounds for users:** wait until the window has stopped growing before you tap.

## How to check

`adb shell dumpsys window` shows `mCurrentFocus`. After the tap it doesn't name the app's window.

It isn't the app's fault: Android's own Settings lost the focus in the same way.

## Tested on

- TB336FU, with a terminal app and with Settings. The date wasn't recorded.
- A user reports that ▤ TB522FU, with a newer ZUI, isn't affected. Which version changed it isn't known.

**Also searched as:** keyboard dead
