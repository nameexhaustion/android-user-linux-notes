---
devices: [TB710FU, TB336FU]
component: "Android IME insets of a floating window"
status: observed
---

# An app's overlay stays hidden under the soft keyboard while its window floats

▤ Lenovo TB710FU · Android 16 (ZUXOS 1.5)<br>
▤ Lenovo TB336FU · Android 15 (ZUI 17)

- **Symptom:** an app draws a toolbar in an overlay at the bottom of the screen and lifts it when the keyboard opens.
  If the app's window floats in the upper half of the screen, the toolbar stays below the keyboard.
- **Cause:** a window's keyboard inset is only the part of that window that the keyboard covers. A window that ends
  above the keyboard gets 0, although the keyboard is open.
- **Fix:** in the app: read the inset from a context as large as the screen, not from the floating window. Built, but
  the toolbar's position wasn't checked afterwards.

## What to do

1. Create a context for the overlay with `createWindowContext(TYPE_APPLICATION_OVERLAY, null)`.
2. Read `getCurrentWindowMetrics().getWindowInsets().getInsets(WindowInsets.Type.ime())` from its `WindowManager`.
3. If the bottom inset is larger than the navigation bar, place the overlay on top of it.
4. "Keyboard visible, but no inset" in the app's own window has two meanings: the keyboard floats, or your window
   doesn't reach down to it. The screen-sized context tells them apart.

## How to check

`adb shell dumpsys window` lists the frames. In the failing case:

| Window | From the top, in pixels |
|---|---|
| App | 395 to 1903 |
| Keyboard | 2272 to 3200 |
| Overlay | 3091 to 3200, under the keyboard |

## Tested on

- Gboard, docked, in portrait, on 4 December 2026. The frames are from the TB710FU.
- ▤ Honor YLE-W09 with MagicOS didn't show the fault.

**Also searched as:** isVisible · freeform · docked keyboard
