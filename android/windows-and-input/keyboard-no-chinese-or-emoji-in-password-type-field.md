---
devices: [TB710FU, PKM110]
component: Android keyboards in visible-password fields
status: workaround-tested
---

# Gboard types only Latin letters, with no Chinese and no emoji, in a terminal or remote-desktop app

▤ Lenovo TB710FU · Android 16 · Gboard<br>
📱 OPPO PKM110 · Android 16 · Sogou keyboard

- **Symptom:** with pinyin selected, Gboard shows a plain QWERTY layout and types the letters. There are
  no candidates. For emoji it says "input area cannot accept emoji".
  With Sogou on the OPPO phone, screenshots of the app are black as well.
- **Cause:** the app declares its input field as a visible password, a common way to switch off
  autocorrect. Keyboards then treat it as a password.
- **Fix:** in the app: ask for plain text without suggestions
  (`TYPE_CLASS_TEXT | TYPE_TEXT_FLAG_NO_SUGGESTIONS`). For emoji this wasn't tried.

![The same pinyin keys typed into two fields. In a password-type field the letters nihao appear and the keyboard offers nothing. In a plain text field it offers Chinese candidates, starting with 你好.](assets/keyboard-no-chinese.svg)

*Illustration. The keyboard is simplified, and the candidates after 你好 are invented.*

## What to do

Return `0x80001` instead of `0x80091` in `EditorInfo.inputType`, and keep the password types for real
passwords. If your app knows what kind of field the program behind it shows, pass that on: a number pad
for a PIN, for example.

Be ready for two changes:

- Handwriting sends composing text, which the keyboard replaces as you write. Sogou does the same with
  English words. The app has to erase and retype it, or show it as a preview.
- To keep a terminal's input out of the keyboard's learning, set `IME_FLAG_NO_PERSONALIZED_LEARNING`.

## How to check

`adb shell dumpsys input_method` prints the field's type. `inputType=0x80091` is the visible-password
type.

## Details

| Keyboard and field type | Result |
|---|---|
| Gboard pinyin, `0x80091` | `nihao` arrives as letters |
| Gboard pinyin, `0x80001` | 你好 arrives as finished text, and Backspace works |
| Gboard English, `0x80091` | each key arrives at once, with no autocorrect |
| Sogou, visible password | screenshots of the app are black |
| Sogou, `0x80001` | screenshots show the app |

### Black screenshots with Sogou

On the PKM110, screenshots of the app were black while Sogou was open on a visible-password field. With
`0x80001` they showed the app, in both English and Chinese mode. Whether Sogou or ColorOS hides the picture
isn't known. Screen sharing wasn't recorded.

## Tested on

- LibreOffice and a terminal in xp. Gboard was floating, not docked. Japanese and Korean weren't tried.
- The black screenshots were seen on 8 October 2026.
- The Chinese fix was tested on the tablet. The same change was made for emoji but not tried there.

## References

- [Termux #1539](https://github.com/termux/termux-app/issues/1539), open since 2020: with Gboard, only the ASCII keyboard
  works in Termux.

**Also searched as:** `TYPE_TEXT_VARIATION_VISIBLE_PASSWORD` · IME · CJK · black screenshot · screenshot is black
