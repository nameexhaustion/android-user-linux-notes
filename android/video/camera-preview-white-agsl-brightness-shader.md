---
devices: [TB522FU]
component: AGSL shader that computes on 0–255 values
status: workaround-tested
---

# A camera preview turns almost white when a brightness shader computes on 0–255 values

▤ Lenovo TB522FU · Android 17 (ZUXOS) · Snapdragon 8 Elite · Adreno 830

- **Symptom:** a camera preview is nearly pure white as soon as a brightness or shadow effect is on, even
  at its lowest setting. With the effect off, the picture is normal.
- **Cause:** probably an overflow. The shader's intermediate values reached about 200 million, and
  half-precision numbers end at 65,504. A mix-up of colour ranges wasn't ruled out.
- **Fix:** in the app: compute on 0–1 instead of 0–255.
  - **Workarounds for users:** turn the effect off.

![The same camera preview twice. Computed on 0–255, it is almost completely white. Computed on 0–1, it is normal.](assets/camera-lift-white.svg)

*Illustration. The scene is invented. The recorded average brightness was 253 of 255 on the left.*

## What to do

Keep every intermediate value small in an AGSL `RuntimeShader`, whatever type you declare. This shader
declared `float`, and the result still looked like reduced precision.

For a lift of the shadows, with `x` as brightness and `k` as strength:

| | Formula | Largest intermediate |
|---|---|---:|
| Fails | `x·(255 − x)²·k`, with `x` from 0 to 255 and `k` as a percentage | about 200,000,000 |
| Works | `x + x·(1 − x)²·k`, with `x` from 0 to 1 and `k` from 0 to 1 | 1 |

Both describe the same curve. Clamp `x` to 0–1 first.

## How to check

Turn the effect to its lowest step. A real brightness curve changes the picture a little. With this fault the
lowest step is as white as the highest.

## Details

Average brightness of the preview in screenshots, from 0 to 255:

| Strength | On 0–255 | On 0–1 |
|---|---:|---:|
| Off | 153.9 | 147.7 |
| 15% | 253.1 | 151.3 |
| 30% | 253.0 | 154.3 |
| 50% | not measured | 159.0 |
| 80% | 253.1 | 167.1 |

The camera's scene and exposure moved between captures, so the two columns differ even with the effect off.

The change to 0–1 fixed the picture, and it changes both the size of the numbers and the range. That is why
the test can't tell an overflow from a wrong colour range.

## Tested on

- The camera preview in the settings of xp. Android drew its interface with Vulkan.
- The old shader wasn't compared on another GPU.

**Also searched as:** RenderEffect · half precision · mediump · 65504 · white preview · shadow lift
