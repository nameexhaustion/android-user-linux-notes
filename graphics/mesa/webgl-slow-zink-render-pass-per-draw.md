---
devices: [TB710FU]
component: Mesa Zink, barriers with unified image layouts
status: workaround-tested
---

# WebGL runs about ten times slower because Zink starts a new render pass for every draw

▤ Lenovo TB710FU · Android 16 · Adreno 750, Turnip

- **Symptom:** a page with thousands of small draws is about ten times slower in Chrome for Linux than in
  Chrome for Android. The draw-call test of Basemark Web 3.0 shows it.
- **Cause:** the page draws into a texture that is still bound for reading from the step before. Zink
  adds a barrier for that reading on every draw, although the shader doesn't read the texture. Each
  barrier ends the render pass, which is costly on this GPU.
- **Fix:** in Mesa: hold the barrier back until a shader reads the texture.
  - **Workarounds for users:** start Chrome with `--use-angle=vulkan`, which avoids Zink.

## What to do

**In Mesa,** the code is `zink_update_barriers()`. With `driver_workarounds.general_layout` it sends every
queued image to a barrier and skips the "bound but not used" test that the other path makes. Keep an
attachment queued if no bound shader samples it.

**As a user,** try the flag for WebGL pages that are slow. It drew this test correctly. Video, other WebGL
content and power use weren't checked with it.

## How to check

Count the render passes in a frame, with a GPU trace for example. If the number is close to the number of
draws, this is the fault.

## Details

| Chrome on the same tablet, 3,000–6,000 draws at a time | Draws per second |
|---|---:|
| Android's Chrome, Qualcomm's OpenGL driver | 1.1–1.2 million |
| Linux, Zink unchanged | about 117,000 |
| Linux, Zink with the barrier held back | 330,000–390,000 |
| Linux, `--use-angle=vulkan` | 420,000–450,000 |

The remaining gap to Android's Chrome is about three times. Both Linux paths share it.

## Tested on

- A local copy of the test, drawing into a 1920 × 1080 texture. The benchmark's own score also depends on
  the panel's refresh rate, so draws per second are compared instead.
- Zink on Turnip. Mesa's main branch had the same code on 2 October 2026. By 22 December the code around it had changed.

**Patches from xp:** [zink-defer-unsampled-attachment-barrier](<../../patches/mesa/zink-defer-unsampled-attachment-barrier.patch>)

**Also searched as:** draw calls
