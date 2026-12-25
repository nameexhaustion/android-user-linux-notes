---
devices: [TB710FU]
component: Mesa's threaded context (u_threaded_context)
status: observed
---

# Minecraft sometimes crashes seconds after starting on Zink, in zink_kopper_acquire_submit

▤ Lenovo TB710FU · Android 16 · Adreno 750, Qualcomm driver

- **Symptom:** now and then the game crashes with `SIGSEGV` 7 to 11 seconds after the start, while it
  loads resources.
- **Cause:** Mesa records OpenGL calls on one thread and runs them on another. When the list of render
  passes grows, the first thread moves it in memory while the second still reads the old place.
- **Fix:** in Mesa: allocate the list at its largest size, so that it never moves. No series of starts
  with this change is recorded.
  - **Workarounds for users:** use Minecraft's own Vulkan renderer, which doesn't run this code.

## What to do

In `tc_batch_renderpass_infos_resize()`, the array starts with room for 10 render passes and grows by 10.
Allocate `TC_SLOTS_PER_BATCH + 2` entries at once, about 80 KB per batch. Every new entry comes with a
call in the batch, so more are never needed.

## How to check

The crash is in `zink_kopper_acquire_submit`, called from `begin_rendering`, on the driver thread. The
resolve attachment is then no resource but a pointer into the C library's heap.

## Details

A render pass can continue from one batch into the next. The old batch then holds a pointer to the first
entry of the new one. The driver thread follows it while the program's thread is still adding entries. The
resize corrects the stored pointer, but not the copy that the driver thread has already read. That copy
points to freed memory.

## Tested on

- Minecraft 26.3 with Mesa 26.0.8 and Zink. The crash was traced from memory contents and Mesa's source.
- A series of starts with the change isn't recorded.
- Mesa's main branch still had the code on 22 December 2026. The fault is in shared
  Mesa code, so other drivers with render-pass tracking could hit it too.
- Render-pass tracking had another fault, which filled
  [Discord's icons](discord-icons-solid-squares.md). Its fix doesn't cover this one.

**Patches from xp:** [tc-renderpass-info-array-never-moves](<../../patches/mesa/tc-renderpass-info-array-never-moves.patch>)

**Also searched as:** use-after-free
