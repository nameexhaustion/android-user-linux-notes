---
devices: [LDY-AN00]
component: Claude Desktop in xp on the Honor LDY-AN00
status: observed
---

# Claude Desktop on the Honor LDY-AN00 shows coloured specks and solid blocks instead of letters

📱 Honor Magic8 Pro Air (LDY-AN00) · Claude Desktop 20.3155.1 (Electron 45.8.2) · Mesa 26.2.4, Zink on Mali-G1-Ultra MC12

- **Symptom:** some letters turned into solid blocks the colour of the text. The model name and button labels
  became unreadable. Coloured specks appeared, and parts of the home screen covered the model menu.
- **Cause:** unknown.
- **Fix:** none known.
  - **Workarounds for users:** quit Claude Desktop and open it again. This worked once. xp kept running
    and graphics acceleration stayed on.

![Coloured squares cover part of Claude Desktop and blocks replace the model name. After reopening Claude, the greeting and model name are readable.](assets/claude-reopened.svg)

*Reconstruction. The positions and approximate colours of the squares come from the recording.
The blocks in the model name follow a separate still image. The window, text and mascot are invented.*

## The same damage disappears and comes back

The coloured squares kept coming back in the same places as the mascot moved. While the controls
were visible, they lost detail first. Then the squares appeared and much of the greeting and prompt disappeared. When
the squares cleared, the greeting came back, but some letters stayed unreadable.

![The same coloured squares disappear and return as the sleeping mascot gains a second and then a third sleep mark.](assets/claude-recurrence.svg)

*Reconstruction of the right side of the window in frames 11, 26 and 66, counting from zero.
The invented mascot moves and gains sleep marks as in the recording. The greeting returns in the
middle view, but the prompt below it stays damaged.*

**The squares are in the recording.** A fault in the phone's screen alone couldn't put them there.
They couldn't be left over from playing an earlier frame either. We decoded seven frames separately,
each without any earlier frames. Three showed the same 53 squares in the middle of the window and
four showed none. All seven matched normal playback pixel for pixel.

The recording can't tell us where the damage began. Reusing a damaged image and drawing the same
mistakes afresh would look alike.

## Tested on

Seen once on this phone on 26 December 2026, during a session that included the first sign-in.
Signing in again with a fresh profile and reopening Claude repeatedly didn't bring the fault back.
The installed xp version wasn't recorded.

**Also searched as:** missing text · solid squares · garbled text · rendering artefacts
