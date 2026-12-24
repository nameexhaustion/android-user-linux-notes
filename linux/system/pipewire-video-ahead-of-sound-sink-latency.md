---
component: Custom PipeWire sinks and sources (SPA plugins) without a port Latency
status: workaround-tested
---

# The picture runs ahead of the sound with a custom PipeWire output

PipeWire 1.6 with an output plugin of one's own · seen on Android

- **Symptom:** in Chrome, YouTube's picture is ahead of the sound. After pausing, the sound goes on for a moment, and
  after resuming it starts late.
- **Cause:** the output plugin tells PipeWire its delay only in the graph's clock. PipeWire's streams don't pass that
  on: programs learn only what is published as the port's `Latency`, and this plugin published none.
- **Fix:** in the plugin: publish the measured delay as the `Latency` parameter of the port.

## What to do

1. Measure the whole way from the port to the speaker: your own buffer, the system's buffer, mixer and route. On
   Android, `AAudioStream_getTimestamp` covers the part behind AAudio.
2. Put the frames in `min_rate` and `max_rate`, and the part that depends on the block size in `min_quantum` and
   `max_quantum`. PipeWire multiplies the latter by the current block size.
3. Average it, and publish only real changes. Each one makes PipeWire work out the latencies of its graph again. xp
   averages over about 16 cycles and publishes when the value moved by 5 ms, at most once a second.
4. Publish a first estimate before the first measurement, such as what your buffer holds at the start.

Do the same for a microphone, or the sound of a recording lies late against its picture.

Bluetooth and Android's power-saving output add the most delay, so test with them.

## How to check

While something plays, find the sink's input port with `pw-cli ls Port`, then run
`pw-cli enum-params <port id> Latency`. If all values are 0 although your output buffers sound, this is the fault.

## Details

In PipeWire 1.6.2, `pw_stream_get_time_n` starts from a delay of 0 and adds the published `Latency`. The clock's `delay`
field isn't used there. PipeWire's PulseAudio server answers its clients from the same numbers.

## Tested on

- xp's own sink and microphone on Android, with PipeWire 1.6.12, 29 October 2026. The change was made for the reported
  fault. No measurement of the offset before and after is recorded.
- The code was read again in 1.6.2 on 23 December 2026. PipeWire's own ALSA plugin wasn't affected.

## References

- PipeWire: [`stream.c`](https://gitlab.freedesktop.org/pipewire/pipewire/-/blob/1.6.2/src/pipewire/stream.c)

**Also searched as:** `pw_stream_get_time` · `SPA_PARAM_Latency` · `spa_latency_info` · `GET_PLAYBACK_LATENCY` · `GET_RECORD_LATENCY` · lip sync · A/V sync · audio delay · `spa_io_clock delay`
