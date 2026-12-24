---
component: Chrome for Linux without PipeWire's client library
status: workaround-tested
---

# Chrome's screen-share picker offers only tabs, no windows or screens

Linux on Wayland · seen with Chrome Dev 157

- **Symptom:** when a site asks to share the screen, Chrome's picker lists only Chrome tabs. The Window and
  Entire screen choices are missing.
- **Cause:** on Wayland, Chrome captures the screen through `libpipewire`. It loads the library only when
  needed and its package doesn't ask for it, so a small install or a container may not have it.
- **Fix:** in the package, system image or container that provides Chrome: include PipeWire's client
  library and its configuration.
  - **Workarounds for users:** install both, then restart Chrome.

![Chrome's share dialog. Without libpipewire it offers only Chrome Tab. With it, Window and Entire screen are there too.](assets/chrome-share-picker-tabs-only.svg)

*Illustration. The dialog is simplified and the tab names are invented.*

## What to do

On Ubuntu 26.04:

```sh
sudo apt install libpipewire-0.3-0t64 libpipewire-0.3-modules libspa-0.2-modules pipewire-bin
```

`pipewire-bin` matters because it holds `/usr/share/pipewire/client.conf`. With the library but without that
file, sharing can be offered and then stop at once.

A PipeWire server and a desktop portal must also be running. An ordinary Wayland desktop has both. A
container needs access to the ones outside.

## How to check

`ldconfig -p | grep libpipewire-0.3` prints nothing when the library is missing.

If sharing starts and ends immediately, run the app with `PIPEWIRE_DEBUG=4` and look for
`can't load config client.conf: No such file or directory`. Discord's own log says only "Linux screen capture
ending due to internal error: Capture thread has finished".

## Tested on

- Chrome Dev 157 on Ubuntu 26.04 in xp. An install without the library showed neither Window nor Entire
  screen. Another one that happened to have it could share.
- The missing `client.conf` was seen with x86 Discord under the FEX emulator. That Discord wasn't retested in
  the same record.
- An ordinary desktop was not tested.

**Also searched as:** getDisplayMedia · libpipewire-0.3.so.0 · `pw_context_new` · Discord Go Live · WebRTC
