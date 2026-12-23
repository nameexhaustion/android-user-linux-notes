---
devices: [CPH2343]
component: Android's EventHub and keyboards made with uinput
status: reproduced
---

# A virtual keyboard made with uinput types nothing on Android 13

📱 OPPO CPH2343 · Android 13 (ColorOS 13)

- **Symptom:** a remote-control tool creates a keyboard through `/dev/uinput`. Creating it works and events are
  accepted, but no key arrives in any app.
- **Cause:** the keyboard declares every key code, including `BTN_TOUCH`. Android 13 sees `BTN_TOUCH` without `ABS_X`
  and `ABS_Y` and takes the device for an external stylus only. It loads no key layout.
- **Fix:** in the tool: leave out the key codes from 0x140 to 0x14f.

## What to do

1. When you call `UI_SET_KEYBIT` in a loop, skip 0x140–0x14f. These are the buttons of pens and touchpads
   (`BTN_TOOL_PEN` … `BTN_TOOL_QUADTAP`, with `BTN_TOUCH` at 0x14a).
2. If you need one of them, send it another way or make a second device for it.

The rest can stay, up to `KEY_APPSELECT` (580), which Android maps to Recents.

## How to check

Look for your device in `adb shell dumpsys input`. A working keyboard has the classes `KEYBOARD | ALPHAKEY` and a key
layout file such as `Generic.kl`. With this fault it is listed as an external stylus without a layout.

## Tested on

- CPH2343, 1 November 2026. After the change `dumpsys input` listed it as a keyboard with `Generic.kl`. Typing through
  the finished app wasn't tried.
- ▤ Lenovo TB336FU with Android 15 wasn't affected: the same device stayed a keyboard. Which Android version changed
  this wasn't looked up.
