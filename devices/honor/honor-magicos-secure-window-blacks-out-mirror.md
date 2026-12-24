---
devices: [YLE-W09]
component: MagicOS screen mirroring and FLAG_SECURE
status: observed
---

# The whole mirrored screen goes black on MagicOS while an app shows a protected window

▤ Honor YLE-W09 · Android 17 (MagicOS 11) · Snapdragon 8 Gen 5 · Adreno 829

- **Symptom:** a mirrored screen is completely black. Other apps and the wallpaper are missing from the
  mirror too.
- **Cause:** a window on the screen is marked secure (`FLAG_SECURE`), so that it can't be captured. On this
  tablet the whole mirrored picture goes black, not only the area of that window.
- **Fix:** in the app with the protected window: set `FLAG_SECURE` only while sensitive content shows. The
  protection itself works as intended.
  - **Workarounds for users:** to go on mirroring, close the protected window.

![Two views of a mirrored screen. While a secure window is open, the whole mirror is black. Without one, it shows the desktop with all its windows.](assets/secure-window-black-mirror.svg)

*Illustration. The desktop is invented. In the measurement, every sampled pixel of the mirror was black.*

## What to do

**If you develop an app with `FLAG_SECURE`:** the flag hides more here than your window. While it is set, a
person who mirrors the screen loses the picture of every app. Set it for the screens that show sensitive
content and clear it afterwards, rather than for the whole app. Keep it wherever the content needs it.

**If you develop a mirroring tool:** a black frame may be this protection and not a failure of your stream.
Tell the viewer so, instead of restarting.

**If you mirror your screen:** close windows that may hold protected content, such as banking apps, password
managers or private browser tabs, one at a time.

## How to check

Close the protected window and start the mirror again. If it now shows the screen, the window was the reason.

## Details

| Shown on the mirrored display | Sampled pixels in the mirror |
|---|---|
| Magenta test window, not secure | 68.7% magenta |
| The same window, secure | 100% black, including the 31% outside the window |

A later test used a small secure layer instead of a window that fills the screen. It also turned the whole
picture black, including an ordinary coloured patch beside it.

## Tested on

- Mirrors made from `adb shell`, of a monitor on 30 November 2026 and of the tablet's own screen on
  19 December (MagicOS 11.0.0.108). Android's own screen-share dialog and wireless projection weren't tested.
- A secure app window that covers only part of the screen wasn't tested, only the small layer.
- When a window disappears from the mirror only while you resize it, see
  [the resize panel](honor-magicos-resized-window-missing-from-mirror.md).

**Also searched as:** black mirror · black screen while mirroring · scrcpy black
