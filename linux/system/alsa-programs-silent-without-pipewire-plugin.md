---
component: ALSA's default device in a container or root filesystem that uses PipeWire
status: workaround-tested
---

# ALSA programs are silent in a container, or `snd_pcm_open` fails with error -6

Linux in a container, `chroot` or app without a sound card of its own · seen on Ubuntu 26.04

- **Symptom:** programs that use PulseAudio or PipeWire play sound, but those that only know ALSA stay silent.
  `speaker-test` fails, or a program logs `snd_pcm_open` with error -6 ("No such device or address").
- **Cause:** ALSA's default device is a sound card, and there is none. Or ALSA's settings already name PipeWire, but
  the plugin isn't installed.
- **Fix:** install `pipewire-alsa` and `pipewire-bin` in the container.

## What to do

```sh
sudo apt install pipewire-alsa pipewire-bin systemd-standalone-sysusers
```

- `pipewire-alsa` makes PipeWire ALSA's default device.
- `pipewire-bin` has `/usr/share/pipewire/client.conf`. PipeWire clients can't connect without it.
- `systemd-standalone-sysusers` keeps apt from installing systemd, which the `pipewire` package otherwise prefers.
  **Leave it out where systemd is installed.** The two conflict.

The container also needs the PipeWire socket of the system outside, normally `$XDG_RUNTIME_DIR/pipewire-0`.

**If YouTube in Chrome stops at 0 seconds,** install `libpulse0`. Chrome loads this PulseAudio library only while running,
and its package doesn't ask for it. Without it, Chrome falls back to ALSA, finds no device there, and the video doesn't
start.

## How to check

`speaker-test -c 2 -t sine -l 1`, from the package `alsa-utils`, should play a tone on each side.

## Tested on

- x86 programs under the FEX emulator in xp, 19 October 2026. `speaker-test` failed with error -6, and played once
  `pipewire-alsa` was in. Error -6 is the case where the settings are there and the plugin isn't.
- xp's Ubuntu images install the same packages for ARM64 programs. The silence before that is noted, but not a
  separate measurement.
- The YouTube stall was seen in Chrome in new Ubuntu systems in xp, on two phones, by 1 October 2026. xp's
  images have included `libpulse0` since.
- Docker and Podman on an ordinary computer were not tested.

## See also

[Other packages an x86 root filesystem lacks](../fex-and-wine/fex-x86-apps-missing-egl-pipewire-alsa-packages.md)

**Also searched as:** YouTube stalls at 0 seconds · ENXIO
