---
devices: [TB336FU]
component: Apps that forward physical keys after Gboard handles them
status: workaround-tested
---

# Space keeps repeating after you switch languages in Gboard

▤ Lenovo TB336FU · Android 15 (ZUI 17)

- **Symptom:** with the screen keyboard hidden, switch to Korean and tap Space once on a physical
  keyboard. In an app that forwards keys to another program, spaces keep appearing until you press
  another key or change focus.
- **Cause:** Gboard can take so long over the first press that it hands the release back first. The app
  ignores the release because the key isn't down yet. It then forwards the press and leaves the key down.
- **Fix:** in the app, keep an early release and send it just after the matching press.
  - **Workarounds for users:** switch focus to stop the repeat. Leave the screen keyboard open when switching languages.

## What to do

1. When a release comes back for a key you haven't sent down, save its scan code, keyboard ID and
   `getDownTime()` (when the press began).
2. When the press comes back, check that it's the same key on the same keyboard and that its down time
   is no later than the one on the release. If so, send the press and release together.
3. Keep the latest release for each key. It can cover two delayed presses after two quick taps.
   Ignore it for a press that began later, or you could cut short a real hold.

## How to check

Hide the screen keyboard before switching to Korean. Log the order in which the app gets the two events
back. On the TB336FU, Gboard returned the release (`ACTION_UP`) 65 ms after a Space tap and the press
(`ACTION_DOWN`) 85 ms after the same tap. If the release never comes back, see
[Backspace stays held down](backspace-stays-held-and-keeps-deleting.md).

## Tested on

- In xp on the TB336FU, the first Space stuck in 31 of 60 trials. After the fix, all 60 gave one space,
  including 31 where the release came first. Holding Space still repeated until release.
- With the fix, Korean Tab and Chinese Space also worked in 20 of 20 trials each. Both came back in
  reverse order in some trials. With the keyboard left open, Korean Space hadn't stuck even before the fix.

**Also searched as:** stuck key · key repeat · `ACTION_UP before ACTION_DOWN`
