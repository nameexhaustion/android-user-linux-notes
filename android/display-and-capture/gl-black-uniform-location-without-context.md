---
devices: [TB336FU]
component: "OpenGL ES calls without a current context, glGetUniformLocation"
status: workaround-tested
---

# OpenGL ES draws black without an error because a uniform's location was looked up without a context

▤ Lenovo TB336FU · Android 15 · Mali-G57, Arm driver r38p1

- **Symptom:** a textured shape is black on a Mali device. `glGetError` reports nothing. Logcat has one line: "call to
  OpenGL ES API with no current context".
- **Cause:** `glGetUniformLocation` was called when no EGL context was current. Android then returns 0, which looks like
  a valid location. On this GPU, 0 was the texture sampler, so a later `glUniform1i` changed that instead.
- **Fix:** in the app: look up locations while the context is current, right after linking the program.

![Four numbered tiles of the same picture. Not turned, it is right. Turned by 90, 180 or 270 degrees, it is all black.](assets/turned-copy-black.svg)

*Illustration with an invented picture. Which turns were black is as recorded on a Mali-G57.*

## What to do

1. Keep linking and all `glGetUniformLocation` and `glGetAttribLocation` calls together, between `eglMakeCurrent` and
   its release.
2. Don't rely on a check for -1. A lookup without a context gives 0, not -1.
3. Treat the log line as an error. Android prints it only once per thread.

## How to check

Search logcat for `no current context`. Then print each location twice, once where your code looks it up and once just
before drawing. Different numbers mean this fault.

## Details

In a test program with the same shader, the sampler had location 0 and the integer uniform location 1. With the integer
written to 0, the picture was right only for the value 0, and black for 1, 2 and 3. So the fault can hide until the
value changes. In xp it showed only when the tablet was turned.

The driver decides the numbering, so the same mistake may do no harm on another GPU.

## Tested on

- TB336FU, on 22 December 2026, with the test program and in xp, where the lookup was a mistake of xp's own. With the
  right location, all four values drew correctly.
- Other GPUs weren't tested with the mistake.

## References

- AOSP: [`egl.cpp`](https://android.googlesource.com/platform/frameworks/native/+/main/opengl/libs/EGL/egl.cpp),
  `gl_no_context()`, which logs the line and returns 0

**Also searched as:** black texture · libEGL
