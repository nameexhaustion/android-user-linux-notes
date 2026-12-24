---
devices: [CPH2343, TB710FU]
component: Desktop portal backends built on Android's MediaProjection
status: workaround-tested
---

# Android asks twice for permission when Chrome for Linux shares the screen once

📱 OPPO CPH2343 · Android 13 (ColorOS 13)<br>
▤ Lenovo TB710FU · Android 16

- **Symptom:** a desktop portal passes Chrome's screen share on to Android's capture. The user has to allow each share
  twice.
- **Cause:** Chrome opens one portal session for the preview in its picker, closes it, and opens a second one for the
  share. Android's permission covers only one capture.
- **Fix:** in the portal backend: when the first session closes, keep its capture for about 10 seconds. Give it to the
  session that brings its restore token.

## What to do

1. If the program asks to remember the choice (`persist_mode` in `SelectSources`), return a `restore_token` from
   `Start`.
2. When that session closes, keep the running capture for 10 s under the token.
3. If a new session comes with the token, give it the same capture and a new token. Otherwise end the capture.
4. Send the last picture again when the new session starts to read. Android only sends a frame when the screen changes.

Accept each token once, and only from the same program.

**If Chrome's window flickers as the dialog opens:** start Android's dialog from the activity in front, in its task.
Started in a task of its own, it made the window lose and regain the focus.

## Details

On Android 14 and later, a second `createVirtualDisplay` on the same `MediaProjection` throws an exception. So a new
capture always needs a new permission.

## Tested on

- Chrome 154 for Linux with xp's portal, 5 October 2026: one dialog for each share on the CPH2343. On the TB710FU,
  sharing from Chrome worked too.
- Other browsers weren't tried.

## References

- Portal: [ScreenCast](https://flatpak.github.io/xdg-desktop-portal/docs/doc-org.freedesktop.portal.ScreenCast.html)
- Android: [media projection](https://developer.android.com/media/grow/media-projection)

**Also searched as:** MediaProjection.createVirtualDisplay · SecurityException · createScreenCaptureIntent · consent dialog
