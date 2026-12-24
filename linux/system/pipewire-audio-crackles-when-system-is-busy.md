---
devices: [PKM110]
component: PipeWire's PulseAudio server, playback request size
status: workaround-tested
---

# Audio crackles in PulseAudio apps on PipeWire while the system is busy

📱 OPPO PKM110 · Android 16 (ColorOS 16) · Dimensity 8350

- **Symptom:** clicks or static in playback while other programs start processes or read many files. A
  purely computing load doesn't cause it.
- **Cause:** a low-latency app keeps only about one block of sound (20 ms) ready. If it runs a few milliseconds
  late, PipeWire has nothing to play and inserts silence.
- **Fix:** in PipeWire's configuration: ask for larger blocks, with `pulse.min.req = 1024/48000`. Playback is
  then about 40 ms further behind.

## What to do

Try it on one app first:

```sh
PULSE_PROP='pulse.min.req=1024/48000' <app>
```

If that helps, set it for all PulseAudio apps in `~/.config/pipewire/pipewire-pulse.conf.d/crackle.conf`
and restart `pipewire-pulse`:

```
pulse.properties = {
    pulse.min.req = 1024/48000
}
```

Leave it off where delay matters, such as playing an instrument.

## How to check

Play a steady tone, then run several `find /usr` loops beside it. If the clicks come with those but not with
loops that only compute, it is this fault. If `pw-top` counts errors for the output device itself, the delay is in
PipeWire or the driver, and this setting won't be enough.

To count clicks instead of listening for them:

1. Play a 440 Hz sine and record the output's monitor with `parecord`, as 16-bit samples at 48 kHz.
2. Predict each sample from the two before it: `x[n] = 2·cos(2π·440/48000)·x[n-1] − x[n-2]`.
3. A sample more than 400 away from its prediction is a glitch. Count at most one for every 10 ms.

Ignore one at the start and one at the end. On Android, a load with many processes can also get the player itself
[killed](../../android/app-sandbox/processes-killed-sigkill-phantom-process-limit.md).

## Details

A 20 ms client played a tone for 45 s, with a mixed load of file searches and new processes during the
middle 15 s. The glitches counted in the loaded part, per run:

| Setup | Glitches |
|---|---|
| Unchanged | 10, 6, 2 |
| `pulse.min.req = 1024/48000` | 0, 0 |
| Unchanged, client at nice −19 | 2, 0 |

Raising the app's priority helps for the same reason: it is then less often late. On the tested system, apps
couldn't get realtime priority. A desktop that grants it may never show the fault.

The PipeWire side can be late as well. Its audio thread was up to 30 to 64 ms late under this load, although the
output device rarely ran dry.

## Tested on

- PipeWire 1.6 running inside xp, with a block size (quantum) of 1024 frames at 48 kHz. The test client was a
  small Python program.
- Desktop Linux was not tested.

**Also searched as:** underrun
