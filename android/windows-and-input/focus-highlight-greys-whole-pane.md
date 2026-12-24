---
devices: [TB522FU, CPH2343]
component: Android default focus highlight
status: observed
---

# A whole pane or menu turns grey after a key press because of Android's focus highlight

▤ Lenovo TB522FU · Android 17 (ZUXOS 2.5)<br>
📱 OPPO CPH2343 · Android 13 (ColorOS 13)

- **Symptom:** opening something with the keyboard leaves a whole text area grey, or puts a grey
  rectangle over a menu that sticks out past its rounded corners. Doing the same by touch looks right.
- **Cause:** after a key press Android leaves touch mode and marks the focused view. If the view has no
  focused look of its own, Android covers all of it with a translucent grey.
- **Fix:** in the app: call `setDefaultFocusHighlightEnabled(false)` on the large view or scrolling container,
  and keep a highlight on the items inside it. The effect wasn't checked on a device.

![A new tab is all grey after Ctrl+Shift+T and white after a tap on the plus button.](assets/terminal-new-tab-focus.svg)

*Illustration with an invented terminal. The grey is the measured colour.*

## What to do

Use [`setDefaultFocusHighlightEnabled`](https://developer.android.com/reference/android/view/View#setDefaultFocusHighlightEnabled%28boolean%29)
only on the container. It still takes focus, so keyboard scrolling keeps working. The items need their own
highlight, or keyboard users can't see what is selected.

![A grey rectangle covers a rounded menu and shows outside its corners, while the terminal behind stays white.](assets/terminal-menu-focus.svg)

*Illustration with invented menu items. The rectangle is the scroll container's highlight. The right side is the intended look, not a tested result.*

## How to check

- The grey ends exactly at a view's edges. On a white background it is RGB (224, 224, 224), which is
  black at 12% opacity.
- `adb shell dumpsys window windows` and `adb shell dumpsys SurfaceFlinger` show no dimming layer.
- Open the view with a keyboard or mouse. A finger tap may not show the fault.

## Tested on

- The text pane was seen on the TB522FU in a light theme, only when a program was running in the
  previous tab. Why that matters is unknown.
- The menu was seen once on the CPH2343.
- The change was built, but its effect was not checked on either device.

**Also searched as:** colorControlHighlight · ScrollView · grey overlay · `#E0E0E0` · dimmed
