---
devices: [TB522FU]
component: ZUI floating windows, Activity.requestFullscreenMode
status: workaround-tested
---

# An app's own full-screen button does nothing in a floating window on Lenovo's ZUI

▤ Lenovo TB522FU · Android 17 (ZUXOS 2.5)

- **Symptom:** an app in a floating window asks Android for full screen, and nothing happens. The full-screen
  button in ZUI's own title bar works.
- **Cause:** with Desk mode off, ZUI doesn't allow its floating windows to use `Activity.requestFullscreenMode`.
- **Fix:** in the app: when the request is refused, open the content in a new full-screen task.
  - **Workarounds for users:** use the button in ZUI's title bar.

## What to do

For app developers:

1. Call `requestFullscreenMode(FULLSCREEN_MODE_REQUEST_ENTER, …)` with a callback, and act in `onError`. Without a
   callback the refusal goes unnoticed.
2. Save the floating window's bounds and screen.
3. Start your activity again as a new task in full-screen windowing mode, and move the content there. Then close
   the floating one.
4. To go back, start it again as a floating window with the saved bounds. `FULLSCREEN_MODE_REQUEST_EXIT` undoes only
   a full screen that the same request started.

xp sets the windowing mode through the launch options' bundle, with the key `android.activity.windowingMode`. The
setter for it isn't public.

Use this fallback only after a refusal, and only if the device declares `FEATURE_FREEFORM_WINDOW_MANAGEMENT`.
Elsewhere the way back may not work.

**In Desk mode** the fallback doesn't give a true full screen: ZUI
[keeps the window floating and its bars visible](lenovo-zui-desk-bars-stay-over-full-screen-overlay.md).

## How to check

The callback's error contains "denied by system policy". In `adb shell dumpsys activity activities`, the window's
task shows `fullscreenRequestAllowMode=NONE`.

## Details

After ZUI's own button, the task has `mode=fullscreen`. The new task reached the same state, and going back gave a
floating window with exactly the earlier bounds.

Honor's MagicOS [refuses the same request](../honor/honor-magicos-app-maximize-button-does-nothing.md), and its PC mode needs
another fallback. There, a refused Maximize can leave
[black strips in Linux windows](../honor/honor-magicos-refused-maximize-black-strips.md).

## Tested on

- One app on the TB522FU: 3 of 3 rounds of full screen and back.
- ▤ Lenovo TB336FU with Android 15 isn't affected: it grants the request.

**Also searched as:** freeform · maximize button does nothing
