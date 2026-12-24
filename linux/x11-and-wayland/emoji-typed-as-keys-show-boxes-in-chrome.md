---
component: On-screen keyboards, remote desktops and compositors that type text as key events
status: observed
---

# Emoji typed through a virtual keyboard show as boxes in Chrome on Wayland

Chrome for Linux on Wayland · text sent as key presses through a temporary keymap

- **Symptom:** accented letters and Chinese characters arrive, but an emoji shows as an empty box in Chrome. An
  emoji with a skin tone, or a family emoji, can come out as several characters.
- **Cause:** Chrome's key event has room for one 16-bit character, and most emoji need more. Emoji made of
  several code points also become several key presses.
- **Fix:** in the compositor: send such text as text, with `commit_string` of the protocol text-input-v3, when
  the app has a text field active. This follows from the cause: a check of an emoji in Chrome afterwards isn't
  on record.

![The same text field twice. An accented word and two Chinese characters arrive in both. The emoji after them is an empty box on the left and a smiling face on the right.](assets/emoji-typed-as-box.svg)

*Illustration with an invented page. The right side shows the intended result, not a tested one.*

## What to do

1. Offer `zwp_text_input_manager_v3`. When a window gets the keyboard, send `enter` to its client's text inputs.
2. Note which text input is enabled. Chrome can send `enable` before your `enter` has reached it ([Chromium
   issue 368087674](https://crbug.com/368087674)), so keep an early `enable` instead of dropping it.
3. For text outside ASCII, send `commit_string` and then `done`. The serial in `done` is the number of `commit`
   requests that you have had from this text input.
4. Keep each string within 4,000 bytes, and don't cut inside a character. A Wayland message can't be longer than
   4,096 bytes.
5. If no text input is enabled, fall back to key presses. X11 programs under Xwayland have no text input at all.

A remote desktop or on-screen keyboard outside the compositor can't use this protocol. It needs an input method
protocol from the compositor instead, such as `zwp_input_method_v2`. That wasn't tried.

## How to check

Type 😀 through your keyboard into a page's text field, then paste the same character. If only the typed one is a
box, this is the fault. If both are boxes, a font is missing.

## Tested on

- The box was seen in Chrome in xp, October 2026. The Chrome version and the device weren't recorded.
- Chrome uses text-input-v3 without any flag since version 136, as noted in September 2026.

**Also searched as:** tofu · `zwp_text_input_v3` · non-BMP · ZWJ · wtype
