---
devices: [TB522FU]
component: Android RuntimeShader (AGSL) on Adreno 830
status: reproduced
---

# An AGSL float gives the wrong result for a sampled pixel but the right one for a uniform

▤ Lenovo TB522FU · Android 17 (ZUXOS) · Snapdragon 8 Elite · Adreno 830

- **Symptom:** at gray 238 a shader gives **255** in the red channel instead of **134**. One shade lighter, at 239, it
  gives the right answer, **119**. Pass 238 in from the app as a shader parameter (a *uniform*) and you get the expected 134.
- **Cause:** the product at 238 is just too large for half precision. The error follows that limit even though the
  shader declares the product as `float`. The test didn't show why.
- **Fix:** scale the factors before multiplying them. Check the result on pixels read from an image. A test
  with uniforms alone can pass.

![At gray 238, red is 255 from the image and 134 from a uniform. At 239, both give 119.](assets/agsl-sampled-red.svg)

*The output swatches show only the red channel. This test isolates one product from the brightness effect.*

## How to check

Draw a strip of gray from black to white, one column for each value from 0 to 255. Use an opaque bitmap 256 pixels
wide and 32 high. Draw it at its own size into a `RenderNode` and give the node a
`RenderEffect.createRuntimeShaderEffect(shader, "content")` with this `RuntimeShader`.

```glsl
uniform shader content;
uniform float pct;
half4 main(float2 p) {
    half4 c = content.eval(p);
    float x = float(c.r) * 255.0;
    float y = x * (255.0 - x) * (255.0 - x);
    return half4(half(min(y * 0.00000762939453125, 1.0)), c.gba);
}
```

The last line divides the product by 131,072 so you can read it back as a shade of red. This tests just **one
product** from a [camera brightness effect](../../android/video/camera-preview-white-agsl-brightness-shader.md).
It leaves out the rest of the effect.

1. Draw with `HardwareRenderer` into an `ImageReader` set to `RGBA_8888`. Copy the frame to an sRGB `ARGB_8888`
   bitmap and read `Color.red(bitmap.getPixel(x, 16))`. With just `return content.eval(p);` you should get the
   column number back at every pixel.
2. Run the shader above. Then replace `float x = float(c.r) * 255.0;` with `float x = pct;` and draw once per
   input, setting it with `shader.setFloatUniform("pct", value)`. Here the parameter holds the gray level.

| Input | Product before division | Expected red | From the pixel | From the uniform |
|---:|---:|---:|---:|---:|
| 1 | 64,516 | 126 | 126 | 126 |
| 2 | 128,018 | 249 | **255** | 249 |
| 238 | 68,782 | 134 | **255** | 134 |
| 239 | 61,184 | 119 | 119 | 119 |

## Why 238 and 239?

The largest finite half-precision number is 65,504. For integer inputs from 0 to 255, the product exceeds it
from 2 through 238. Those are exactly the columns where the shader returned 255.

Not every one of those 255s is wrong in this test, because `min` **should** clamp grays 3 through 231 to 255 even
after the division. Only gray 2 and grays 232 through 238 gave 255 in error. In the [full brightness
effect](../../android/video/camera-preview-white-agsl-brightness-shader.md), 255 was wrong for **every gray from 2
through 238** at both strengths tested.

[Android's AGSL reference](https://developer.android.com/develop/ui/views/graphics/agsl/agsl-quick-reference)
lists `float` as `highp` (single precision). The numbers fit an overflow at half precision, but the pixels alone
can't tell us what precision the multiplication used, whether it gave infinity or which part of Android's
graphics stack was responsible.

## Tested on

- Lenovo TB522FU, API 37, on 28 December 2026. All three runs gave the same values. The unchanged strip came
  back exactly.
- A software `Canvas` rejected `RuntimeShader` even when the shader just returned the input pixel. That left
  no software result to compare with the GPU's.
- No other device was tried. The [fix was tested with the full brightness effect](../../android/video/camera-preview-white-agsl-brightness-shader.md).

**Also searched as:** mediump · 65504 · FP16
