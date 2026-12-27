---
devices: [TB336FU, CPH2343]
component: Apps that forward Gboard edits to another program
status: workaround-tested
---

# Gboard deletes the wrong text after you move the cursor, or repeats a word in another field

▤ Lenovo TB336FU · Android 15 (ZUI 17) · Gboard 18.8.4<br>
📱 OPPO CPH2343 · Android 13 (ColorOS 13) · Gboard 18.8.4

- **Symptom:** in an app that forwards typing to another program, start a word, click elsewhere,
  finish the word and press Space. Autocorrect can erase unrelated letters at the new cursor
  position. In Japanese or Korean, the start of the word can reappear in a second field.
- **Cause:** the app's `InputConnection` can't tell Gboard where the cursor moved or what text is there.
  Gboard carries on editing the word it remembers.
- **Fix:** in the app, let Gboard correct only text it typed since the last move or other input. If it was
  still composing a word, ask it to reread the field.

![Both notes have the title “To do”. On the left, autocorrect changes “Bring a tent” to “Bring a don't”. On the right, “Bring a tent” stays intact.](assets/gboard-correction.svg)

*Illustration with invented text. Type “To do” in the title. Click after “te” in “Bring a te”,
type “nt” and press Space. Gboard remembers “do” and adds “nt”. To correct “dont” to “don't”, it
deletes the four letters before the cursor. In the note, those letters spell “tent”.*

## What to do

- **Corrections:** keep track of the letters Gboard has put just before the cursor. Forget them on a
  click, a change of field or input from outside Gboard. If a correction reaches further back, drop
  both the deletion and its replacement. Asking for `TYPE_TEXT_FLAG_NO_SUGGESTIONS` didn't stop corrections.
- **A word still being composed:** when other input interrupts it, leave the unfinished word where it is
  and call `InputMethodManager.invalidateInput` on the view. The next letters start a new word.
  `updateSelection` alone didn't clear the old one.

If you count batches of edits, return `true` from `beginBatchEdit` and have `endBatchEdit` return whether
a batch is still open. On Android 15, when asking the field for fresh text, Android only ends the batch
if the first call returned `true`. Counting it but returning `false` left the next word from the screen
keyboard waiting indefinitely. A physical key could flush the batch and hide the fault.

## How to check

Use two test fields with disposable text. Start a word in one, click in the middle of the other and
finish typing. Log the calls and lengths. In English, Gboard sent `deleteSurroundingText` followed by
`commitText` at the space. Check that the letters already in the second field survive.

## Tested on

- In xp's GTK3 fields on the TB336FU, both the screen keyboard and a physical keyboard with Gboard's bar
  visible could erase unrelated text.
- On the CPH2343, xp limited corrections in English GTK3 and X11 fields. Older text survived a click,
  a switch to a second field and a suggestion chosen after a click.
- On the TB336FU, after the batch fix, interrupted Japanese and Korean words came out right in 18 of 18 screen keyboard
  trials (click, field change or arrow key) and 8 of 8 physical keyboard trials (click or field change).
  In five more trials, Space sent immediately after a tap reached the program before the click and
  finished the word at the old cursor.
- xp can lose a letter typed after it asks for a reset and before Gboard responds. It also can't detect
  a program silently changing its own text. That can still leave Gboard out of date.

**Also searched as:** caret · IME
