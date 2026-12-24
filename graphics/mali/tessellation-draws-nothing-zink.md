---
devices: [PKM110, LDY-AN00]
component: Mesa Zink on Arm's Mali driver (tessellation shaders)
status: reproduced
---

# Tessellated shapes are missing in OpenGL programs on Mali with Mesa Zink

📱 OPPO PKM110 · Android 16 · Mali-G615, Arm driver r44p1<br>
📱 Honor LDY-AN00 · Android 17 · Mali-G1-Ultra, Arm driver r54p1

- **Symptom:** an OpenGL program that uses tessellation shaders leaves out the tessellated parts. The rest of
  the picture is there.
- **Cause:** not known. Nothing is drawn when the evaluation shader reads values that the control shader wrote
  for each vertex. Whether Zink or Arm's driver is at fault wasn't found out.
- **Fix:** none known. In your own shaders, patch outputs (`patch out`) worked where outputs per vertex failed.
  - **Workarounds for users:** turn tessellation off, if the program has a setting for it (not tried).

## What to do

**If you write the shaders,** see whether you can use patch outputs (`patch out`) instead of outputs per vertex.
Those worked.

**As a user,** turn tessellation off if the program has a setting for it. That follows from the symptom and wasn't
tried.

## How to check

Run the tessellation tests of [Piglit](https://piglit.freedesktop.org/), `arb_tessellation_shader@execution`. If
`trivial` passes and `1in-1out` fails, it is this fault.

## Details

| Test | Arm r54p1 | Arm r44p1 |
|---|---|---|
| All of `arb_tessellation_shader@execution` | 67 of 1,731 pass | Count not recorded |
| `1in-1out`, `tcs-abs-float` | Fail | Fail |
| Patch outputs, `trivial`, isolines | Pass | Not recorded |

Turning off each of these didn't help: the repacking of values between shaders, the workarounds for Arm's driver,
Zink's render pass tracking and Zink's shader optimizer.

Another tessellation fault in Zink was fixed later in the same private build, after it was found on
📱 Samsung SM-S731B. There the two shaders declared their shared values differently. The Mali phones weren't
tested again with that change, so it may or may not help here.

## Tested on

- Both phones on 24 October 2026, with a private build of Mesa, in xp.
- Mesa without private changes, and a Vulkan program without Zink, weren't tried.
- ▤ Lenovo TB336FU (Arm r38p1) skipped the test, because its OpenGL version is too low.

**Also searched as:** tess control shader · tess evaluation shader · missing geometry · `GL_PATCHES`
