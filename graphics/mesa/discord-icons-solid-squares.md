---
devices: [TB710FU]
component: Mesa's threaded context with Zink render-pass tracking
status: fixed-upstream
fixed_in: "Mesa 26.2.0 (!42222); follow-up fix 745709a0 in 26.2.5"
---

# Discord's channel icons turn into solid squares with Mesa Zink

▤ Lenovo TB710FU · Android 16 · Adreno 750, Qualcomm driver 512.762.37

- **Symptom:** soon after Discord starts, some channel icons flicker between their shape and a solid
  square while the list scrolls. Later it stops.
- **Cause:** after an upload, Mesa's two threads disagree about which drawing pass needs the stencil
  that confines the fill to the icon's shape, so the fill covers the whole box.
- **Fix:** fixed in Mesa 26.2.0, with a follow-up in 26.2.5.
  - **Workarounds for users:** on an older Mesa, start Discord with `ZINK_DEBUG=norp`.

![Two channel lists. On the left the hash icons are solid squares, one with its top right corner cut out for a lock, and the speaker icon is right. On the right every icon has its shape.](assets/discord-stencil-squares.svg)

*Illustration. The channels are invented. The corner cut out for the lock survives, because only the
stencil is lost.*

## What to do

**In Mesa 26.0,** backport [!42222](https://gitlab.freedesktop.org/mesa/mesa/-/merge_requests/42222)
together with
[745709a0](https://gitlab.freedesktop.org/mesa/mesa/-/commit/745709a000482a4a24c91faef5c5a40bd653a863),
which repairs a regression of the first change. Check first that your distribution hasn't done so.

**As a user:**

1. Update the Mesa that Discord loads. For x86 Discord under FEX, that is the x86 package, even on an
   ARM64 system.
2. If you can't update, quit Discord fully and start it again in one of these ways:
   - with `ZINK_DEBUG=norp` in its environment, which turns off Zink's render-pass tracking;
   - with `--disable-gpu-rasterization`, which moves the drawing of page content to the CPU for that
     launch.

## How to check

Scroll the channel list right after starting Discord, before it has cached the icons, and compare with a
launch that uses either option above.

For a test without Discord, draw into a framebuffer, upload into its colour texture and draw again.
Then draw into a second framebuffer whose stencil should reject everything. Any pixel drawn there is
this fault.

## Details

An upload into a bound attachment ends the current pass on Mesa's recording thread. In 26.0.8 the
driver thread moved to the next pass's record only on a framebuffer change or a flush, so until then it
used the record of the pass before. Zink attaches the stencil only when that record asks for it. Skia,
which draws Chromium's page content, first marks an icon's shape in the stencil and then fills its box,
so without a stencil the whole box is filled.

| The test above, 200 attempts each | Drew outside the stencil |
|---|---:|
| Upload, Mesa 26.0.8 | 200 |
| No upload | 0 |
| Upload, with the upstream changes | 0 |

The squares also appeared in Discord with Turnip, so they don't depend on Qualcomm's driver.

[Mesa 26.2.0](https://docs.mesa3d.org/relnotes/26.2.0.html) lists the first series and
[26.2.5](https://docs.mesa3d.org/relnotes/26.2.5.html) the follow-up. xp carried both on 26.0.8. It
dropped them with Ubuntu's 26.2.4, which already tracks the end of framebuffer access.

## Tested on

- Discord 1.0.161 for x86 under FEX, Mesa 26.0.8.
- The two launch options were checked in Discord. The upstream changes were checked only with the
  reduced test.

**Also searched as:** transparent SVG
