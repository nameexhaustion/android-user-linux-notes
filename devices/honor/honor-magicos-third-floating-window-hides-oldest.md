---
devices: [YLE-W09]
component: MagicOS floating window limit
status: observed
---

# Opening a third floating window makes the oldest one disappear on Honor's MagicOS

▤ Honor YLE-W09 · MagicOS, tablet mode

- **Symptom:** two apps float on the screen. When you bring up a third, the oldest window disappears.
- **Cause:** outside PC mode, MagicOS shows at most two floating windows. It moves the oldest one to its floating
  ball, and the app keeps running.
- **Fix:** none known. An app can't raise the limit.
  - **Workarounds for users:** open the hidden window again from the floating ball. For more windows at once, use PC mode,
    which has a higher limit.

## What to do

- **In an app:** don't treat a window that becomes invisible here as closed.
- **On the tablet:** nothing is lost. The hidden app wasn't closed.

## How to check

`adb shell dumpsys activity activities | grep mode=freeform` lists the floating tasks. The hidden one is still
there, with `visible=false`.

## Details

The rule is in MagicOS's own window service, read from its code: two windows, or one on a narrow screen. PC mode
has a separate limit, whose value wasn't read. The global setting `hn_freeform_max_count` looks like the limit
but only counts tips that were shown.

## Tested on

- ▤ YLE-W09 on 28 October 2026. That PC mode allows more comes from the code.
- Honor's phones weren't tried.

## References

- Honor: [multi-window support page](https://www.honor.com/cn/support/content/zh-cn15895130/) (Chinese), which gives
  tablets a limit of two floating windows

**Also searched as:** limitForegroundFreeformStackCount · MagicPad 4
