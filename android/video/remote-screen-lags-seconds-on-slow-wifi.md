---
devices: [PKM110]
component: Video streaming over UDP from an Android device
status: workaround-tested
---

# A remote screen lags by seconds on slow Wi-Fi

📱 OPPO PKM110 · Android 16 (ColorOS 16), 2.4 GHz Wi-Fi

- **Symptom:** the picture of a remote screen follows several seconds late, and the delay doesn't go away.
- **Cause:** the encoder sends more than the Wi-Fi can carry, and the surplus waits on the phone. A 4 MB send buffer
  held 1.5–3.9 seconds of video.
- **Fix:** in the app that sends: use a small send buffer, and set the bitrate from the delay that the viewer
  measures.
  - **Workarounds for users:** choose a lower bitrate or size in the app, or use 5 GHz Wi-Fi.

## What to do

1. **Make the socket's buffer small.** Set `SO_SNDBUF` to about 512 KB.
2. **Measure the queue, not the loss.** For each complete frame, the viewer takes arrival time minus capture time. The
   clocks needn't agree: the smallest value of the last 10 seconds is the zero point, and what lies above it is the
   queue.
3. **Lower the bitrate while running,** with `MediaCodec.setParameters` and `PARAMETER_KEY_VIDEO_BITRATE`.
4. **Raise it carefully,** and only to what the connection has been seen to carry.

These values worked in the test. They are a starting point:

| Queue | Bitrate |
|---|---|
| Over 100 ms, or a frame was lost for good | × 0.7 |
| Over 30 ms | × 0.85, at most every 300 ms |
| Under 12 ms for a second, with at least half the rate in use | × 1.04 every 200 ms |

- **Ignore the queue for 600 ms after a key frame.** A key frame is large, and the frames behind it wait.
- **A still screen proves nothing about the connection,** because it sends almost no data. Send filler data for 1.5
  seconds before you raise the rate. Drop the attempt as soon as the queue grows.

## How to check

Show the queue from step 2 beside the bitrate. If it grows steadily, the sender is too fast. If it is small and the
picture is still late, look at the encoder or the viewer.

## Details

The app had sent 19–36 Mbit/s, and the access point had to repeat a sixth of the packets. With the change, the sender
went down to 3.4 of 8 Mbit/s at a queue of 31 ms. The slowest 5% of the frames were 37 ms behind the fastest.

## Tested on

- xp's remote screen helper from the PKM110 to a ▤ Honor YLE-W09, with a test viewer, 29 October 2026. The app's own
  viewer wasn't tried then.

**Also searched as:** video-bitrate · latency · rate control
