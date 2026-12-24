---
devices: [SM-X610, TB336FU]
component: Hardware HEVC encoder limits (Exynos, MediaTek)
status: workaround-tested
---

# Screen mirroring stays black because the HEVC encoder fails with NO_MEMORY at full size and refresh rate

▤ Samsung SM-X610 · Android 16 · Exynos 1380 · Mali-G68<br>
▤ Lenovo TB336FU · Android 15 · MediaTek MT6835 · Mali-G57

- **Symptom:** a screen stream never starts, or starts again every few seconds, on a tablet whose encoder
  accepts the screen's size.
- **Cause:** the encoder also has a limit on blocks per second. 2560 × 1600 fits at 60 fps, but at the
  panel's 90 fps it exceeds the limit and the encoder fails to start with `NO_MEMORY`.
- **Fix:** in the app: check size and frame rate together, and fall back to a smaller size or another
  codec when the encoder won't start.
  - **Workarounds for users:** choose a smaller size or a lower frame rate.

## What to do

1. Ask `VideoCapabilities.areSizeAndRateSupported(width, height, fps)` with the rate you will really use.
   `isSizeSupported` alone is not enough.
2. Some encoders list 60 fps at most and still run faster, so a "no" above 60 may be worth one try.
3. If `configure` or `start` fails, create a new codec and try the next size or codec. Repeating the same
   request fails the same way.
4. Round the size to the encoder's step. The TB336FU's MediaTek encoder takes only multiples of 16.

## Details

| SM-X610, HEVC | Blocks per second | Result |
|---|---:|---|
| Limit of the encoder | 306,000 | |
| 2560 × 1600 at 60 fps | 240,000 | reported as supported |
| 2560 × 1600 at 90 fps | 360,000 | `NO_MEMORY` at start |
| 2304 × 1440 at 90 fps | 291,600 | streams |

The block counts are calculated for blocks of 32 × 32 pixels, the size that agrees with all three results.

## Tested on

- xp's remote screen, with a test client receiving the 2304 × 1440 stream.
- The multiple-of-16 rule comes from the TB336FU's `c2.mtk.hevc.encoder`, at sizes up to 1664 × 1040.

**Also searched as:** black screen
