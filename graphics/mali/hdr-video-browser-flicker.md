---
devices: [PKM110]
component: Arm's Mali Vulkan driver r44p1 (dynamic rendering)
status: workaround-tested
---

# HDR video makes the whole browser flash on Mali-G615

📱 OPPO PKM110 · Android 16 · Dimensity 8350 · Mali-G615 MC6, Arm driver r44p1

- **Symptom:** when an HDR stream starts in windowed Chrome for Linux, the video and the page around it
  flash. Local HDR clips play correctly.
- **Cause:** Chrome switches to a wider pixel format for HDR. When a new image view gets the address of
  a destroyed one, the driver goes on writing the old format.
- **Fix:** in a layer or renderer: keep a destroyed view alive until every command pool that drew to it
  has released its resources.
  - **Workarounds for users:** switch to fullscreen and back, which stopped it in one session.

![Nine frames of a browser playing a video. In frames 3 and 6 the whole window is squeezed into the left half in wrong colours, and the right half shows an older frame. With the workaround all frames are correct.](assets/mali-hdr-flicker.svg)

*Illustration of the recorded order: with three buffers, every third frame was bad. The page and its
colours are invented.*

## What to do

These steps are for a renderer or a Vulkan layer.

- **Quick test:** use a new command pool when the format changes, or keep the old view alive. Either one
  prevents the fault.
- **Lasting fix:**
  1. Record which views each command pool has rendered to.
  2. When the program destroys a view that a pool still holds, delay the real destruction.
  3. Add `VK_COMMAND_POOL_RESET_RELEASE_RESOURCES_BIT` to that pool's next reset.
  4. When no pool holds the view, destroy it, and only then its image.

A renderer that resets only command buffers, never pools, needs another way to retire these views, or
they pile up.

xp does this in the Vulkan layer it puts between Mesa Zink and the driver.

## How to check

With Android's Vulkan loader, one command pool and dynamic rendering, repeat these steps while
alternating between `R8G8B8A8_UNORM` and `R16G16B16A16_SFLOAT`:

1. Create an image and a view.
2. Clear and draw, then copy the image out and check its bytes.
3. Destroy the view and the image.

An affected round returns pixels in the previous round's format. After a clear to
(0.25, 0.5, 0.75, 1), a wide pixel read `4080bfff 4080bfff`, which is the four-byte colour twice.

## Details

A four-byte pixel fills only half of the space meant for an eight-byte one, so each row is squeezed into
the left half and the right half keeps old data. Read as floating-point colour, pairs of the narrow
pixels can be extremely bright.

![One 32-byte row, twice. With four bytes per pixel, A to D fill the first 16 bytes and old data stays in the rest. With eight bytes per pixel they fill the row.](assets/hdr-row.svg)

*Illustration of one row. A to D are neighbouring pixels, the scale counts bytes, and padding is left out.*

| What changed in the test | Wrong rounds, of five that used the wide format |
|---|---:|
| Nothing | 5 |
| Pool reset without the release flag | 5 |
| Command buffer reset, or allocated again | 5 |
| Old view kept alive, image and memory still reused | 0 |
| New command pool, or pool reset with the release flag | 0 |

It happens in the other direction too, and with linear images. It didn't happen with render pass and
framebuffer objects in place of dynamic rendering. All this suggests that the pool keeps the format under
the view's address, but the driver's internals are unconfirmed.

In Chrome, 7 of 7 HDR streams showed bad frames without the workaround and 10 of 10 were clean with it.
It added the release flag to 33–46 of about 4,000 resets, all in the first ten seconds, and frame times
didn't change measurably.

[Arm erratum 3786926, page 25](https://documentation-service.arm.com/static/6867b07546dc1e49e34b800d#page=25)
describes a related dynamic rendering fault on r49p1–r49p2 and r50p0–r51p0. The driver tested here is
outside those ranges, and a common cause is unconfirmed.

## Tested on

- 📱 PKM110 only: Chrome for Linux with HDR streams, and the format test on Android's own Vulkan loader.

**Also searched as:** FP16 · VkImageView
