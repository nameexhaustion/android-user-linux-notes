---
devices: [TB522FU]
component: Qualcomm's Vulkan driver, shader compiler
status: workaround-tested
fixed_in: "Qualcomm 512.842, the first tested version without the fault"
---

# Shader computes `a || !b` wrongly on Adreno 830 with driver 512.800

▤ Lenovo TB522FU · Android 16 · Adreno 830, Qualcomm driver 512.800.76<br>
▤ Honor YLE-W09 · Adreno 829, Qualcomm driver 512.842.44, not affected

- **Symptom:** a shader takes the wrong branch. A `switch` with `default:` in the middle, followed by a
  fall-through, gives wrong values under Mesa Zink.
- **Cause:** a compiler fault in Qualcomm's driver. For `(i == 0) || !(i == 1)` it returns `i == 1` if
  `i == 1` is also used elsewhere in the shader.
- **Fix:** in the shader, or in a driver layer that rewrites it: write the expression as `!(!a && b)`.
  Qualcomm's driver 512.842 didn't have the fault.
  - **Workarounds for users:** use Turnip, or a driver from 512.842.

## What to do

In your own shader, change the expression. The compiler also gets it right if the second comparison is
written as `i != 1`.

In a driver layer, rewrite each SPIR-V `OpLogicalOr` that has an `OpLogicalNot` operand into the form
above. The result is always the same, so it's safe to apply everywhere. xp does this before 512.842.

## How to check

```glsl
bool a = i == 0;
bool b = i == 1;
bool z = a || !b;   // wrong: z equals b
```

Write both `z` and `b` to the output, so that `b` is used a second time. In Piglit, the test is
`glsl-1.30@execution@switch@fs-default-notlast-fallthrough`.

## Details

| Form | Result on 512.800 |
|---|---|
| `a \|\| !b`, with `b` used elsewhere | wrong |
| The same with the operands swapped, or `!b` written as a selection | wrong |
| `b` used only in this expression | correct |
| Comparison with a value that isn't a constant | correct |
| `a && !b`, `a \|\| b`, `!(!a && b)` | correct |

Zink turns the `switch` into this expression, so the driver never sees a `switch`.

## Tested on

- With the rewrite, one more of 6,545 Piglit subtests passed on the TB522FU and none got worse. Turnip was
  correct on the same tablet.
- Drivers older than 512.800 weren't tested for this.

**Also searched as:** switch fall-through · De Morgan
