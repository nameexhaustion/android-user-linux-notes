---
component: "Android 12 limit on overlays that let touches through"
status: observed
---

# An overlay window that lets touches through looks faded

Android 12 and later

- **Symptom:** a floating window over other apps is drawn slightly see-through, although its colours are opaque.
- **Cause:** a rule since Android 12. A window that covers other apps and lets touches pass to them may be at most 80%
  opaque, so that it can't hide what you are tapping.
- **Fix:** in the app: if the overlay doesn't have to pass touches on, leave out `FLAG_NOT_TOUCHABLE`. It is then drawn
  fully opaque.

![A floating trackpad over a picture, twice. On the left the hills and coloured squares behind it show through. On the right it is solid.](assets/overlay-looks-faded.svg)

*Drawn with the exact 80% opacity. The trackpad and what lies behind it are invented.*

## What to do

- **A window that appears during a drag,** such as a menu under a held finger, can be touchable. The finger that
  is already down stays with the window where it began, so the new window doesn't take it.
- **A touchable overlay takes every tap on its area.** Make it only as large as what it shows, and remove it promptly.
- **If touches must pass through,** design for 80%. Use strong contrast, and don't rely on exact colours. The limit
  is `InputManager.getMaximumObscuringOpacityForTouch()`.

## How to check

Show the overlay over a white and then over a black app. If its colours change, it isn't opaque.

## Tested on

- An overlay of xp, on 22 October 2026. The device wasn't recorded.

**Also searched as:** `TYPE_APPLICATION_OVERLAY` · untrusted touch · alpha 0.8
