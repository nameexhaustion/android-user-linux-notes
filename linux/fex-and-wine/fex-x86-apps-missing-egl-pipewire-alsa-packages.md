---
devices: [TB710FU]
component: x86-64 root filesystem for FEX, built from Ubuntu's base archive
status: workaround-tested
---

# x86 Discord or Parsec quits, loses screen sharing or has no sound under FEX

▤ Lenovo TB710FU · Android 16 · Snapdragon 8 Gen 3, and a second install

- **Symptom:** an x86 app installs without errors under the FEX emulator. Then it quits with "GPU process isn't
  usable", its screen share ends at once, or it can't open a sound device.
- **Cause:** these apps load some libraries only while running, and their packages don't ask for them. A desktop has
  them already. A small x86 root filesystem doesn't.
- **Fix:** install the missing packages in the x86 root filesystem, not in the ARM64 system around it.

## What to do

Run this inside the x86 root filesystem, for example through a [`chroot` with a FEXServer of its
own](fex-programs-exit-at-start-fexserver-socket.md#apt-in-a-chroot):

```sh
apt install libegl1 libgles2 libegl-mesa0 \
  libpipewire-0.3-modules libspa-0.2-modules pipewire-bin pipewire-alsa
```

| What you see | Package that was missing |
|---|---|
| "Could not dlopen native EGL: libEGL.so.1", three failed starts of the GPU process, then "GPU process isn't usable" | `libegl1`, with `libgles2` and `libegl-mesa0` |
| A screen share ends as soon as it starts. Discord's log says "Capture thread has finished" | `libpipewire-0.3-modules` and `libspa-0.2-modules` |
| The same, and PipeWire's log says `can't load config client.conf` | `pipewire-bin` |
| `snd_pcm_open` fails with error -6 | `pipewire-alsa` |

The sound error has a twist. FEX shows the ARM64 system's files wherever the x86 root filesystem has none. The app
therefore finds the ARM64 system's ALSA settings, which name PipeWire as the default device, but no x86 plugin for it.

## How to check

- For EGL, look for `libEGL.so.1` under `usr/lib/x86_64-linux-gnu` in the x86 root filesystem.
- For PipeWire, start the app with `PIPEWIRE_DEBUG=4`. The app's own log doesn't name the missing file.
- For sound, run the x86 `speaker-test` from `alsa-utils`.

## Tested on

- FEX-2610 with a root filesystem made from Ubuntu 26.04's amd64 base archive, in xp, 15 to 19 October 2026.
- **PipeWire's modules:** Discord 1.0.161 could share its screen on the TB710FU after two other faults were fixed as
  well.
- **EGL:** seen with Discord 1.0.162 on the second install. Discord ran there two days later. No separate
  before-and-after test was recorded.
- **`pipewire-bin`:** the missing file was read from the log. Whether Discord could then share wasn't recorded.
- **`pipewire-alsa`:** `speaker-test` failed with the same error and played once the package was in. Parsec's next log
  had no sound error.

## See also

- [Chrome's share picker offers only tabs](../apps/chrome-share-picker-shows-only-tabs.md), the same gap without FEX
- [Parsec disconnects with `decode_frame[341] = -17`](../apps/parsec-no-video-decoder-with-ffmpeg-8.md)
