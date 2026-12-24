---
devices: [PKM110]
component: Chrome's password encryption at start, gnome-keyring
status: workaround-tested
---

# Chrome on Linux never loads a page: a keyring dialog waits behind its window

📱 OPPO PKM110 · Android 16 (ColorOS 16) · Dimensity 8350

- **Symptom:** with a new profile, every tab stays at "Loading…". There is no error.
- **Cause:** at start, Chrome asks the keyring for the key that encrypts saved passwords. The keyring shows a dialog,
  and Chrome's own window opens over it. Until you answer, Chrome's network code waits.
- **Fix:** in the window manager or desktop: keep the keyring's prompt above other windows, or bring it back when
  one covers it.
  - **Workarounds for users:** move or minimize Chrome and look for a password or "new keyring" dialog. Answer it, or cancel it.

![A browser window twice, with a tab that says Loading and an empty page. On the left a dashed outline shows where a dialog lies unseen behind the window. On the right the dialog, about a new keyring, is in front.](assets/chrome-loading-hidden-dialog.svg)

*Illustration. The dashed outline isn't on the screen. The look and words of the dialog are invented.*

## What to do

Cancelling is safe for browsing: Chrome continued at once and loaded the page. It may ask again at the next start.
Without the keyring, Chrome encrypts saved passwords with a key that is the same in every installation, so anyone who can
read the profile folder can read them (read in Chromium's source).

If you write a compositor or launcher:

- Raise a waiting prompt whenever another window opens over it.
- Don't hide the only way back to it. Here a notification for the prompt was folded into a group with others.

On Android, the same thing happens to an app's own prompts. See
[a permission or fingerprint prompt hides behind the app's window](../../android/app-sandbox/permission-or-fingerprint-prompt-hidden-behind-app-window.md).

## How to check

Start Chrome from a terminal with a new profile, and list the windows. If a keyring dialog is open, cancel it. The
page loads right away if this was the cause.

## Tested on

- Chrome 154 with gnome-keyring in xp, on 5 October 2026. The prompt was drawn by xp, not by GNOME's own dialog.
- With the prompt brought back on top, the page loaded after the answer. A desktop Linux computer wasn't tried.

**Also searched as:** `os_crypt` · libsecret · gcr-prompter · password dialog · blank tab
