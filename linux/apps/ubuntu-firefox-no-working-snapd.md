---
component: Ubuntu's firefox package, which installs a snap
status: workaround-tested
---

# `apt install firefox` installs no browser in a container or Android app: "System doesn't have a working snapd"

Ubuntu 26.04

- **Symptom:** `apt install firefox` prints `System doesn't have a working snapd`, and there is no Firefox afterwards.
- **Cause:** Ubuntu's `firefox` package holds no browser. It asks snapd to install the Firefox snap, and snapd needs
  systemd and the right to mount file systems. Containers, `chroot` and [Android
  apps](../../android/app-sandbox/containers-flatpak-fail-no-namespaces-mount-fuse.md) usually lack them.
- **Fix:** none needed in Firefox: Ubuntu made this choice on purpose.
  - **Workarounds for users:** install Firefox from Mozilla's own apt repository.

## What to do

1. Add Mozilla's repository. Compare the key's fingerprint with
   [Mozilla's instructions](https://support.mozilla.org/en-US/kb/install-firefox-linux):

   ```sh
   sudo install -d -m 0755 /etc/apt/keyrings
   curl -fsSL https://packages.mozilla.org/apt/repo-signing-key.gpg |
     sudo tee /etc/apt/keyrings/packages.mozilla.org.asc >/dev/null
   echo "deb [signed-by=/etc/apt/keyrings/packages.mozilla.org.asc] https://packages.mozilla.org/apt mozilla main" |
     sudo tee /etc/apt/sources.list.d/mozilla.list
   ```

2. Prefer it over Ubuntu's package. Without this, apt takes Ubuntu's, whose version number counts as higher:

   ```sh
   sudo tee /etc/apt/preferences.d/mozilla <<'EOF'
   Package: firefox firefox-l10n-*
   Pin: origin packages.mozilla.org
   Pin-Priority: 1001

   Package: firefox
   Pin: version 1:1snap*
   Pin-Priority: -1
   EOF
   ```

3. Install it:

   ```sh
   sudo apt update
   sudo apt install firefox
   ```

## How to check

`apt-cache policy firefox` should name `packages.mozilla.org` beside the candidate. A version that starts with `1:1snap`
is Ubuntu's.

## Tested on

- Ubuntu 26.04 in xp. On x86-64, 30 September 2026: Ubuntu's package gave the message and no browser, and Mozilla's
  installed and drew a page. On arm64, 29 November 2026: Mozilla's Firefox 161 installed and printed its version.
- Docker and `chroot` weren't tried.

**Also searched as:** `1:1snap1`
