---
devices: [TB522FU]
component: AGSL shadow lift in a camera preview
status: workaround-tested
---

# A camera preview turns almost white when a brightness shader lifts the shadows

▤ Lenovo TB522FU · Android 17 (ZUXOS) · Snapdragon 8 Elite · Adreno 830

- **Symptom:** a camera preview is nearly pure white as soon as a brightness or shadow effect is on, even
  at its lowest setting. With the effect off, the picture is normal.
- **Cause:** the shader multiplies three brightness values and a percentage before dividing, so the product can
  reach nearly 200 million. The wrong results fit an overflow, even though the shader uses `float`.
- **Fix:** work on 0–1, or scale the factors before multiplying them.
  - **Workarounds for users:** turn the effect off.

![The same camera preview twice. Computed on 0–255, it is almost completely white. Computed on 0–1, it is normal.](assets/camera-lift-white.svg)

*Illustration. The scene is invented. The recorded average brightness was 253 of 255 on the left.*

## What to do

For a shadow lift of 15%, pass **15** as `pct`. Read the pixel with `half4 c = content.eval(p);` and compute its
brightness `x` and the new brightness `l` on 0–1. This is what fixed xp's preview.

```glsl
float x = clamp(dot(float3(c.rgb), float3(0.299, 0.587, 0.114)), 0.0, 1.0);
float l = min(1.0, x + x * (1.0 - x) * (1.0 - x) * pct * 0.01);
return half4(clamp(c.rgb + half(l - x), 0.0, 1.0), c.a);
```

**You can keep 0–255 too.** The old shader multiplied the weighted brightness by 255 and used this curve.

```glsl
float l = min(255.0, x + x * (255.0 - x) * (255.0 - x) * pct / 6502500.0);
```

At gray 85 and 80% lift the numerator is `85 × 170 × 170 × 80`, or 196,520,000, and the divisor is
`255 × 255 × 100`. Divide each factor by its share first and you get the same curve without the large product.

```glsl
float l = min(255.0, x + x * ((255.0 - x) / 255.0) * ((255.0 - x) / 255.0) * (pct / 100.0));
```

In both 0–255 versions, add `(l - x) / 255.0` to each colour channel.

## How to check without a camera

Draw [a strip of 256 grays through the shader](../../graphics/adreno/agsl-float-sampled-pixels.md#how-to-check).
Read the red channel at each pixel. At 15% lift, gray 85 should come out at about 91. At 80% it should reach
about 115. The old shader gave **255 both times**.

![At 80% lift, the old shader turns almost the whole strip white. Gray 85 becomes 255 on the left and 115 on the right.](assets/camera-lift-ramp.svg)

*The strips show the measured red channel in gray. The original 0–255 shader on the left multiplies before
dividing. Dividing first also works on 0–255.*

Changing the order of operations was enough:

| Shader | Red channel in three runs |
|---|---|
| Pass-through shader (`return content.eval(p);`) | Every gray came back unchanged |
| Old, on 0–255 | Every gray from 2 through 238 came back at 255 at both settings |
| Old, with the divisor passed in as a uniform | The same grays still came back at 255 |
| On 0–255, dividing first | Within 1 of the rounded curve at every gray |
| On 0–1 | Within 1 of the rounded curve at every gray |

A [test of the product alone](../../graphics/adreno/agsl-float-sampled-pixels.md) also found the error at the
limits of half precision. It didn't establish which precision was used.

## What the camera showed

In xp's settings, turn Shadow lift from Off to its lowest step. With the old shader the picture went as white as
at the highest step. The camera stream sent to Linux programs looked normal; it used a table on the CPU.

The table gives the **average brightness of the preview** in screenshots, on a scale of 0 to 255. The old shader
stayed near white at every strength measured, while the new one brightened the picture step by step.

| Strength | Old shader, on 0–255 | New shader, on 0–1 |
|---|---:|---:|
| Off | 153.9 | 147.7 |
| 15% | 253.1 | 151.3 |
| 30% | 253.0 | 154.3 |
| 50% | not measured | 159.0 |
| 80% | 253.1 | 167.1 |

The camera's scene and exposure moved between captures, so the two columns differ even with the effect off.

## Tested on

- Lenovo TB522FU, API 37. The camera test on 28 November 2026 used xp's GPU preview. Android drew the interface
  with Vulkan.
- The strip test on 28 December 2026 used an offscreen `HardwareRenderer` on the same tablet. Only the 0–1 fix
  was tried with the camera. No other GPU was tested.

**Also searched as:** RuntimeShader · RenderEffect · mediump · 65504 · white preview
