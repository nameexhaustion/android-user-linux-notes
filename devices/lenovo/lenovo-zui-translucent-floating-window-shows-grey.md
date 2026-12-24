---
devices: [TB710FU, TB522FU]
component: ZUI's window shell
status: observed
---

# A translucent floating window shows flat grey behind it on Lenovo's ZUI

▤ Lenovo TB710FU · Android 16 (ZUXOS 1.5)<br>
▤ Lenovo TB522FU · Android 16 (ZUXOS 2.0)

- **Symptom:** a see-through window shows a flat light grey while it floats, instead of the wallpaper or the
  apps behind it.
- **Cause:** ZUI's window shell fills the area behind every floating window with an opaque colour, also when
  the window is translucent.
- **Fix:** partial, in the app: you can't make the area transparent, but you can choose its colour.

![The same translucent terminal twice. Floating, it shows a flat light grey. Maximized, the wallpaper shows through.](assets/terminal-glass-tb710fu.svg)

*Illustration. The grey is the measured colour; the wallpaper is invented. That it stays sharp on the right is
[a separate ZUI fault](lenovo-zui-window-blur-not-drawn.md).*

## What to do

Set an opaque colour that suits the window with
[`TaskDescription.Builder.setBackgroundColor`](https://developer.android.com/reference/android/app/ActivityManager.TaskDescription.Builder#setBackgroundColor%28int%29).
Android rejects a partly transparent one. Use an opaque look while the window floats, since what shows
through is only your own colour.

## How to check

In `adb shell dumpsys SurfaceFlinger`, find the layer of the window's *task*. It has an alpha of 1 and the
app's background colour. For the affected terminal that was RGB (238, 237, 244). A floating Files window on
the TB522FU had a white one, matching its own background colour.

## Details

In the TB522FU's system UI, the shell sets the task's colour from `TaskDescription.getBackgroundColor()` and
passes only red, green and blue, so the layer is always opaque. Android's own desktop windowing code has the
same option, an opaque background for transparent windows.

## Tested on

- One translucent terminal on both tablets. A maximized window on the TB710FU has no such colour behind it.
- In Desk mode on the TB522FU, a maximized window showed nothing through either, although it had no such colour.
- What a task without any background colour shows was not tried.

**Also searched as:** translucent window · acrylic · freeform · `ENABLE_OPAQUE_BACKGROUND_FOR_TRANSPARENT_WINDOWS`
