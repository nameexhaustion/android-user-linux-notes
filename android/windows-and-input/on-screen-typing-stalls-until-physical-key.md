---
devices: [TB336FU]
component: Apps that batch edits in an Android InputConnection
status: reproduced
---

# On-screen typing stalls until you press a physical key

▤ Lenovo TB336FU · Android 15 (ZUI 17) · Gboard 18.8.4

- **Symptom:** start a Japanese or Korean word in Gboard, click in another field and type there
  on the screen. The next word never appears. Pressing a physical key can make the waiting text
  appear all at once.
- **Cause:** the app opens a batch to send several edits together, but returns `false` from
  `beginBatchEdit`. Android takes that to mean no batch was opened and skips `endBatchEdit`
  when it refreshes the field. The app keeps waiting for the batch to end.
- **Fix:** in the app's `InputConnection`, return `true` from `beginBatchEdit` when you start a batch.
  From `endBatchEdit`, return `true` only if another batch is still open.

## Why a physical keyboard hides it

**Test with the on-screen keyboard alone.** In xp, a physical key that Gboard passed back
through `sendKeyEvent` made the app send the waiting edits before the key.

When a click interrupts a word, xp calls `InputMethodManager.invalidateInput` to stop Gboard
[repeating the word in the new field](gboard-corrects-wrong-word-after-caret-moves.md).
On Android 15, `RemoteInputConnectionImpl.scheduleInvalidateInput` calls `beginBatchEdit`, then
`finishComposingText`. It calls `endBatchEdit` only if the first call returned `true`.
xp counted the batch but returned `false`.

## How to check

Log each batch call, its return value and the number of open batches. After the field change,
check that the count returns to zero and the next word appears without a physical key press.

## Tested on

In xp's GTK3 fields on the TB336FU on 25 December 2026, the next word failed to appear in
12 of 12 on-screen trials. With the batch fix and the other changes to how xp handles an
interrupted word, all 18 on-screen trials passed (click, field change or arrow key, Japanese
and Korean). The batch fix wasn't tested on its own.

**Also searched as:** IME · soft keyboard · hardware keyboard
