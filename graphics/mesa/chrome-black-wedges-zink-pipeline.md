---
devices: [TB710FU]
component: Mesa Zink on drivers without dynamic primitive topology
status: workaround-tested
fixed_in: "Mesa 26.2.6 and 26.3.0"
---

# Black triangles cover part of Chrome after the on-screen keyboard closes, with Mesa Zink

▤ Lenovo TB710FU · Android 16 · Adreno 750, Qualcomm's driver

- **Symptom:** when the touch keyboard closes and Chrome grows into the free space, black triangles
  flash over the page for about a second.
- **Cause:** Zink draws a strip of two triangles with a pipeline made for separate triangles, so the
  second one is missing. This happens only where the driver's dynamic topology is unavailable or
  turned off.
- **Fix:** fixed in Mesa 26.2.6, where Zink picks the right pipeline.
  - **Workarounds for users:** update to Mesa 26.2.6 or later. On an older Mesa, use Turnip, which has dynamic
    topology.

![Eight frames of Chrome while the on-screen keyboard closes. Before the fix, black triangles cover parts of the page in two of them. After the fix the page is always complete.](assets/chrome-keyboard-wedges.svg)

*Illustration. The page and the order of the frames are invented. The triangles are drawn where the
keyboard was, from memory; their exact size and places are uncertain.*

## What to do

If you maintain Zink or a layer below it, check what happens when `VK_EXT_extended_dynamic_state` is
hidden. xp hides it on Qualcomm's driver, because dynamic topology there draws nothing for triangle
strips. On Mesa older than 26.2.6, also make every change of primitive mode select the pipeline again,
as xp's own change did.

## How to check

With dynamic topology disabled, draw a triangle list, then a four-vertex triangle strip, and change no
other state. If half of the strip is missing, the list's pipeline is still bound.

## Details

Zink fixes the topology when it creates such a pipeline, but looked for a new one only when the kind of
primitive changed. A list and a strip are both triangles, so the list's pipeline stayed. While Chrome
grows, it draws its page tiles as four-vertex strips right after a list.

One keyboard run had 35 bad frames. With the change, two further runs had none.

## Tested on

- Chrome for Linux on the TB710FU. A replay of Chrome's drawing commands matched Turnip after the
  change.
- That was xp's own change on an older Mesa. The upstream fix compares the pipelines themselves, which
  covers this case too, but it was not run on this tablet.

## References

- [Mesa !45224](https://gitlab.freedesktop.org/mesa/mesa/-/merge_requests/45224), the upstream fix. It was
  written for triangles followed by lines, a different way to reach the same mistake.

**Patches from xp:** [zink-mode-change-rebinds-pipeline-without-dynamic-topology](<../../patches/mesa/zink-mode-change-rebinds-pipeline-without-dynamic-topology.patch>)

**Also searched as:** black wedges
