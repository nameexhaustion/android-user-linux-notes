---
devices: [TB336FU, PKM110, LDY-AN00]
component: Arm's Mali Vulkan driver (shader compiler), through Mesa Zink
status: workaround-tested
---

# Old OpenGL programs draw textures in one colour on Mali with Mesa Zink

▤ Lenovo TB336FU · Android 15 · Mali-G57 MC2, Arm driver r38p1<br>
📱 OPPO PKM110 · Android 16 · Mali-G615 MC6, Arm driver r44p1<br>
📱 Honor LDY-AN00 · Android 17 · Mali-G1-Ultra MC12, Arm driver r54p1

- **Symptom:** a program that uses OpenGL's fixed-function texturing draws the whole texture in the
  colour of its first corner.
- **Cause:** the driver reads zeros when a fragment shader takes one input as two pieces with a gap
  between them, so every texture coordinate becomes `(0, 0)`.
- **Fix:** in a layer above the driver: read the input as one full vector and pick the components from
  it.
  - **Workarounds for users:** run the program with software rendering.

![One texture drawn twice. On the left it is red all over. On the right its corners are blue, white, red and green.](assets/mali-texture-probe.svg)

*Illustration of the test below, which drew off screen.*

## What to do

- **In a layer above the driver,** rewrite the fragment shader's input. The vertex shader writes a full
  `vec4`, but the fragment shader reads a `vec2` at component 0 and a separate scalar at component 3 of
  the same location. Read one `vec4` instead. xp does this on Arm's driver.
- **In a program,** draw with your own shaders and explicit texture coordinates, which work.
- **As a user,** run the program on Mesa's software renderer with `LIBGL_ALWAYS_SOFTWARE=1`.

## How to check

Draw a square texture with a different colour at each corner, using fixed-function calls, and read the
four corners back. Immediate mode, client arrays and vertex buffers all show the fault.

| Corners | Expected | Affected |
|---|---|---|
| Top left and right | 🟦 ⬜ | 🟥 🟥 |
| Bottom left and right | 🟥 🟩 | 🟥 🟥 |

These [Piglit](https://piglit.freedesktop.org/) tests fail as well:
[`fbo-copyteximage-simple`](https://gitlab.freedesktop.org/mesa/piglit/-/blob/6713420eb0791f07f6f589bd6b70184b432cf092/tests/fbo/fbo-copyteximage-simple.c#L31-36),
`fbo-generatemipmap` and `fbo-clear-formats`.

## Details

Ubuntu's unmodified Mesa failed the same tests, and llvmpipe passed them. Shaders that do the same work
with explicit coordinates are right.

With the rewrite, all four corners are correct. In a run of several thousand Piglit tests, failures fell
from 1,071 to 109 on the PKM110 and from 1,066 to 105 on the TB336FU, and no passing test began to fail.

No test yet uses Vulkan alone, without [Zink](https://docs.mesa3d.org/drivers/zink.html).

## Tested on

- ▤ TB336FU and 📱 PKM110, with and without the rewrite.
- 📱 LDY-AN00: with the rewrite turned off, the corner test and the three Piglit tests fail. The colours
  it returned were not recorded.

**Also searched as:** 0,0 · fixed function · glBegin
