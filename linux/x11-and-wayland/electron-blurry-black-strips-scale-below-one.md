---
component: Wayland compositors that advertise a fractional scale below 1 to Chromium
status: reproduced
---

# VS Code or Discord is blurry with black strips at the right and bottom on a screen with a scale below 1

Chromium and Electron 43 on Wayland · an external monitor on an Android tablet at density 155

- **Symptom:** an Electron app is slightly soft on one monitor and has black strips along its right and bottom
  edges. On other screens it is fine.
- **Cause:** the compositor told it a scale below 1, here 0.967. Chromium draws a smaller buffer for that but
  doesn't set the size it should be shown at. The compositor takes the buffer's pixels for the window's size and
  shrinks it again.
- **Fix:** in the compositor: never send a preferred scale below 120, which means 1.0, in
  `wp_fractional_scale_v1`.
  - **Workarounds for users:** choose a larger display size, so that the scale is 1 or more. On Android, a density of 160 is
    a scale of 1.

![The same code editor twice. On the left its text is soft, and a black strip runs down the right edge and along the bottom. On the right it is sharp and fills its window.](assets/electron-black-strips.svg)

*Illustration. The strips are as wide as a scale of 0.967 gives. The editor and the amount of blur are invented.*

## What to do

1. Clamp the value: `preferred_scale = max(120, round(scale × 120))`.
2. Do the same for the scale of the output.
3. If the window must be smaller still, shrink the finished picture yourself instead of asking the client.

## How to check

Compare the size of the client's buffer with the logical size of the window. With this fault the buffer is
smaller, and no `wp_viewport.set_destination` request comes with it.

`adb shell wm density -d <display>` prints a display's density.

## Tested on

- VS Code and Discord in xp's compositor on a monitor with density 155, in October 2026. The tablet's model
  wasn't recorded.
- The clamp is covered by a test with a test client. A look at the two apps afterwards isn't in the record.
- Firefox and GTK 4 weren't checked with a scale below 1.

**Also searched as:** wm density 155 · VSCode blurry · Discord blurry
