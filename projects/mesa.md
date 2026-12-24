[Field guide](../README.md) / [Projects](README.md)

# Mesa: patches and faults

> **Mesa accepts AI-assisted code, with conditions.** Its
> [contribution rules](https://docs.mesa3d.org/submittingpatches.html) ask for an `Assisted-by: LLM` or `Generated-by: LLM` tag on
> such code, and for code comments, commit messages and GitLab comments in the submitter's own words. Most of these patches,
> comments included, were written with AI help. Whoever submits one has to understand it, rewrite its text and add the tag.

xp ships its own Mesa so that OpenGL programs run on the Vulkan drivers of phones and tablets. It is Ubuntu's Mesa 26.2.4 with Zink,
llvmpipe and softpipe. Turnip is built separately from
[a public fork](https://github.com/lfdevs/mesa-for-android-container/tree/406c855703729224ee9eb2cbe9334f687167f99d), at 27.0.0-devel.

xp carries 46 patches for them, all in [patches/](../patches/README.md#mesa), in the order they apply, each marked with its kind:

| Kind | Patches |
|---|---:|
| General: the fault can be met without xp | 34 |
| Backports, or faults upstream has since fixed its own way | 6 |
| Only for xp | 5 |
| [Against Mesa's direction](#not-for-upstream): kept for older drivers, not to be submitted | 1 |

**Good ones to start with** are small, and apply to main or nearly so:
[the render pass array that moves](#threaded-context), [the missing `evaluate_depth_buffer` callback](#threaded-context),
[stale render pass info after a copy](#any-driver), [Arm's `gl_Position` erratum](#arm-mali) and [swapped L4A4](#arm-mali).

**How to read "State".** *Not upstream* means that main at
[`d050e973`](https://gitlab.freedesktop.org/mesa/mesa/-/commit/d050e9730a0541f00759b84ca0144c58669a9452), 22 December 2026, still had the
code that the patch changes. That was checked by reading. Nothing was built or run on main, and open merge requests weren't
searched. *Fixed* means that the upstream change was read, not that xp has tested it.

**Devices.** [The device table](../devices/README.md) shows which models have each GPU and driver. Most tests ran on Mesa 26.0.8, before the patches moved to
26.2.4. After the move, short drawing checks were repeated on Mali-G57, Xclipse 940 and Turnip.

## Zink

### Any driver

| What goes wrong | Where | What the patch changes | State |
|---|---|---|---|
| After a copy or blit that *reads* a bound attachment, the next pass can start without its stencil or depth, so stencil tests pass everywhere | `zink_blit()`, `zink_resource_copy_region()`, `zink_image_subdata()`; needs render-pass tracking | The threaded context ends its info for reads too, but Zink sets `rp_tc_info_updated` only for writes. Set it for a bound source as well, before any early return, and restore it after `util_blitter` | Not upstream. [`a4c07ed8`](https://gitlab.freedesktop.org/mesa/mesa/-/commit/a4c07ed88196) covers writes only |
| [A window repeats part of its content](../graphics/mesa/zink-repeats-part-of-window.md) | `begin_rendering()`; needs render-pass tracking | `cbuf_invalidate` and `zsbuf_invalidate` describe the end of the whole pass, but Zink may split it. Don't turn them into a `DONT_CARE` store | Not upstream |
| Drawing with gaps between draw buffers crashed on Xclipse 940 | `begin_rendering()`, `zink_set_framebuffer_state()` | An unused colour slot keeps layout, load, store and resolve state from an earlier pass. Reset it, and give it `VK_FORMAT_UNDEFINED` | Partly fixed: [`2f42570a`](https://gitlab.freedesktop.org/mesa/mesa/-/commit/2f42570a92ca) (26.2.7, 26.3.3) resets `storeOp` only |
| [WebGL is about ten times slower: one render pass per draw](../graphics/mesa/webgl-slow-zink-render-pass-per-draw.md) | `zink_update_barriers()`; drivers with `general_layout`, seen on Turnip | An attachment that is bound as a texture but not sampled gets a barrier on every draw. Keep it queued until a bound shader samples it | Not upstream; the code around it changed on main |
| Wrong pixels when a tessellation evaluation shader reads only part of a varying | `zink_compiler_assign_io()`; seen on Xclipse 940 | Zink rebuilds the input with a narrower type or another first component than the control shader declared. Copy the producer's declaration if the location isn't shared | Not upstream |
| Wrong mipmaps for formats without linear filtering | `zink_blit()`; seen on Xclipse 940 | For a whole-level 2D blit to the next level, read four clamped texels and blend them in the fragment shader | Not upstream |
| [Zink doesn't start without `VK_KHR_maintenance5`](../graphics/mesa/zink-26-2-needs-maintenance5.md) | `zink_device_info.py`, `zink_resource.c`, `zink_context.c`; Xclipse 940, Mali r38p1 and r44p1, Adreno 619 | Make it optional again. Bring back the default point size, emulated A8, the limit on shader objects, and a second `VkBuffer` on the same memory for texel views | [Not for upstream](#not-for-upstream): Mesa requires it on purpose |
| No `ARB_depth_clamp`, so no OpenGL 3.2, without `VK_EXT_depth_clip_enable` | `zink_init_screen_caps()`; seen on Mali | `depthClampEnable` alone also turns depth clipping off. Offer `depth_clip_disable` when the driver has `depthClamp` | Not upstream |
| [Black triangles in Chrome](../graphics/mesa/chrome-black-wedges-zink-pipeline.md) | `zink_draw()`; drivers without dynamic topology | A strip drawn after a list reuses the list's pipeline. Look the pipeline up again when the mode changes | Fixed in 26.2.6 and 26.3.0: [`4885b45b`](https://gitlab.freedesktop.org/mesa/mesa/-/commit/4885b45b428c), [!45224](https://gitlab.freedesktop.org/mesa/mesa/-/merge_requests/45224) |

- **Invalidation hints.** Ignoring them gives up the bandwidth that a tiler saves on discarded attachments. A better fix would drop the
  hint only for passes that Zink splits.
- **Tested.** A small program for the stale info was wrong in 199 of 200 frames, and in none with the first fix and the
  [threaded context backport](#threaded-context) together. The split-pass program went
  from 79 of 80 bad tile checks to 0 of 120. Eight Piglit draw-buffer cases stopped crashing, and three failing mipmap groups passed.
- **Test again on 26.2.7 or later.** Upstream's later render pass fixes may change the first two rows.

### Qualcomm

These concern Qualcomm's own Vulkan driver, not Turnip.

| What goes wrong | Where | What the patch changes | State |
|---|---|---|---|
| Firefox shows tiles from an earlier frame | `init_driver_workarounds()`; Adreno 750, 512.762 | With every image in `GENERAL`, a memory barrier alone doesn't make colour writes visible to later sampling. Turn `general_layout` off for this driver | Not upstream. [`b057da95`](https://gitlab.freedesktop.org/mesa/mesa/-/commit/b057da956b9c) (26.3.0) changes the same synchronization and wasn't tried |
| Blender's EEVEE kills the process, or its compute pipeline fails | `nir_to_spirv.c`, shared memory; Adreno 750, 512.762 | The compiler fails on atomics in a `Workgroup` array inside a struct. If a shader uses one bit size, emit a plain array | Not upstream |
| OpenGL stops at 3.2 because 10-10-10-2 vertex formats are missing | `zink_screen.c`, `zink_state.c`, `zink_compiler.c`; any driver without them, seen on Adreno 750 | Fetch the attribute as one `R32_UINT` and unpack it in the vertex shader. A shader key says how | Not upstream |
| [Cull distances are ignored](../graphics/adreno/clip-planes-ignored-standalone-clipdistance.md) | `zink_compiler.c`; Adreno 829, 512.842 | Extends [the cull emulation for Mali](#arm-mali) to drivers with native clip distances. Move clip and cull distances independently, and hand the generated geometry shader a copy of the clip distances | Not upstream. Runs only where the driver lacks `shaderCullDistance` |
| [Firefox tiles flash with `ZINK_DEBUG=norp`](../graphics/adreno/firefox-stale-tiles-zink-norp.md) | `zink_resource_invalidate()`; Adreno 750, 512.762 | Without render-pass tracking, ignore invalidation of depth and stencil | Not upstream. Low value: needs `norp` |

- **Tested.** The `GENERAL` fault was found in an `apitrace` replay of Firefox: with layout transitions, all 220 frames matched Turnip.
  Piglit and a still page show no difference on 512.762 or 512.842, so use moving content.
- **Driver versions.** The first, second and last patches apply to every version of the driver. A range would need more devices.

### Arm Mali

Seen on Arm's own driver r44p1 with Mali-G615, unless a row says otherwise. Most rows depend on a missing Vulkan feature, not on the
vendor. In xp, with the depth clamp row above, OpenGL there went from 3.1 to 4.6.

| What goes wrong | Where | What the patch changes | State |
|---|---|---|---|
| The driver's compiler crashes on any geometry shader, including the one Zink makes for `GL_QUADS` | `nir_to_spirv.c`; Arm erratum 3787459, fixed in r47p0. Arm's title is "Incorrect rendering when input gl_Position is declared outside of an input block"; the crash is what was seen here | Put the per-vertex `Position`, `PointSize`, `ClipDistance` and `CullDistance` into one `Block`, as glslang does. Only for drivers before r47 | Not upstream |
| Geometry shaders with line or triangle input draw nothing | `zink_draw()`, `zink_get_gfx_pipeline()`, `zink_create_gfx_pipeline()` | With dynamic topology and a baked line or triangle class, the driver draws nothing. Bake the exact topology for programs with a geometry shader, and set the dynamic one again after each bind | Not upstream. Build on `4885b45b` |
| [`GL_LUMINANCE4_ALPHA4` swaps its two halves](../graphics/mesa/luminance4-alpha4-swapped.md) | `init_driver_workarounds()`; r38p1, r44p1 and Samsung SPAL 25.3.3 | Extend `broken_l4a4` from NVIDIA to Arm and Samsung (two patches) | Not upstream |
| [Firefox's page goes black](../graphics/mali/firefox-page-black-zink-render-pass-tracking.md) | `begin_rendering()`, `unbind_fb_surface()`; r44p1, r54p1 | Store depth at the end of the pass, and delay a colour image's sampling barrier until a draw samples it. Neither alone helps | Not upstream. Root cause unknown |
| Blender refuses to start: no storage buffers in vertex shaders | `zink_init_shader_caps()`, `st_init_limits()`; no `vertexPipelineStoresAndAtomics` | Offer them read-only before the rasterizer, marked `NonWritable`. Writes are dropped with a warning, and no atomic counters are offered | Not upstream. Dropping writes breaks OpenGL's rules |
| No viewport arrays, so OpenGL stops at 4.0 | `zink_draw()`, `zink_compiler.c`; `maxViewports` is 1 | Record the draw once per distinct viewport. The last vertex stage moves vertices meant for other viewports outside the clip volume | Not upstream |
| No dual-source blending or framebuffer fetch, so OpenGL stops at 3.2 | `nir_to_spirv.c`, `zink_compiler.c`; no `dualSrcBlend` or `VK_KHR_dynamic_rendering_local_read` | Read the target with `VK_EXT_shader_tile_image`, and do dual-source blending in the fragment shader | Not upstream. Best split in two |
| No `ARB_cull_distance` | `zink_compiler.c`, `zink_program.c`; no `shaderCullDistance`, also r38p1 | Pass the distances as varyings to a generated geometry shader that drops culled primitives | Not upstream. Programs with their own geometry shader aren't covered |
| No `R11G11B10_FLOAT` vertex format, needed for OpenGL 4.4 | As for 10-10-10-2 under [Qualcomm](#qualcomm) | The same method, with a decoder for the small floats | Not upstream. Needs the 10-10-10-2 change first |

- **Known limits.** The viewport split repeats the vertex work for each viewport, and isn't done during transform feedback. The cull
  emulation uses `VAR28` and `VAR29`, which collide with a program that has 29 or more varyings.
- **Overlap.** With [the split-pass fix](#any-driver) in place, the depth half of the Firefox fix is already covered. The delayed barrier
  is still needed.
- **Tested on r44p1.** Piglit passed all of `arb_blend_func_extended`, `arb_viewport_array`, `arb_fragment_layer_viewport` and the
  `arb_cull_distance` shader tests. In `arb_shader_storage_buffer_object`, 49 of 52 passed; the other three write from the vertex
  shader. Blender's EEVEE render matched llvmpipe's.
- **On r54p1** (Mali-G1-Ultra) the Firefox fault remains. That driver has `multiViewport` and `dualSrcBlend`, so those emulations stay
  off. The topology and L4A4 faults weren't checked there.

### Samsung Xclipse

All on Xclipse 940 with Samsung's own driver, SPAL 25.3.3.

| What goes wrong | Where | What the patch changes | State |
|---|---|---|---|
| Edges have no intermediate shades with 4× multisampling, since Mesa 26.2 | `emit_dynamic_state()`, `zink_create_gfx_pipeline()` | Turning sample locations off dynamically gives coverage at the pixel centre. Leave the state out of ordinary pipelines, and use a separate pipeline for custom locations | Not upstream; this code moved on main |
| Shadow comparisons outside 0 to 1 give wrong results | `zink_compiler.c`, `zink_context.c`, `nir_lower_tex.c` | Fixed-point depth is replaced by a float format, which doesn't clamp the reference. Clamp it in the fragment shader, for those textures only | Not upstream. Better tied to the format replacement than to the driver |
| A video plane's import can pick a memory type that the file doesn't support | `allocate_bo()` | Ask `vkGetMemoryFdPropertiesKHR`, and allocate only from types that both the image and the file allow | Not upstream. It is a general Vulkan rule, limited here to Samsung's linear R8 and RG8 planes |
| [Some textures look blocky](../graphics/mesa/linear-filtering-returns-one-texel.md) | `zink_compiler.c`, `zink_context.c`, `zink_batch.c`; 16-bit normalized, 32-bit float and depth formats | Pair the image with a nearest sampler, gather the neighbours and blend in the shader. 2D fragment samples without mip filtering only | Not upstream. About 380 added lines, and built on other patches here |

**Tested.** All 148 subtests in the affected `texwrap` groups passed; 74 had failed before. Shadow checks passed for direct and projected
lookups. Bindless textures and other shader stages aren't covered.

## Threaded context

| What goes wrong | Where | What the patch changes | State |
|---|---|---|---|
| [Minecraft sometimes crashes seconds after starting](../graphics/mesa/zink-random-crash-threaded-context.md) | `tc_batch_renderpass_infos_resize()` | The array of render pass infos can move while the driver thread reads it. Allocate `TC_SLOTS_PER_BATCH + 2` entries at once, about 80 KB per batch | Not upstream |
| `glEvaluateDepthValuesARB` crashes | `threaded_context_create()`, `trace_context_create()` | Neither wrapper forwards `evaluate_depth_buffer`. Forward it in command order | Not upstream |
| A pass loads, stores or attaches the wrong things after an upload or blit | `u_threaded_context.c` | Backport of ten commits that keep the driver thread's info in step with the recording thread | Fixed in 26.2.7 and 26.3.0: [!45852](https://gitlab.freedesktop.org/mesa/mesa/-/merge_requests/45852) |

**Tested.** The depth call was run on Xclipse 940 with threading on and off. The Minecraft crash was traced from memory contents and the
source. No series of starts with the change is recorded, and there is no reliable test for it.

## Turnip

| What goes wrong | Where | What the patch changes | State |
|---|---|---|---|
| [A phone restarts during 10-bit video](../graphics/adreno/chrome-hdr-video-restarts-phone-adreno-619.md) | Turnip's barriers and render passes, `freedreno_devices.py`; Adreno 619 | An image that leaves `UNDEFINED` keeps whatever compression (UBWC) flags its memory held. Set them to zero for images with blocks smaller than 256 bytes, and leave memory alone that another process may hold | Not upstream. [!19316](https://gitlab.freedesktop.org/mesa/mesa/-/merge_requests/19316), open, does this for the Adreno 650 |

- **Origin.** It is a port of [Armada's patch for the Adreno 650](https://github.com/armada-os/armada/pull/1154), turned on for the Adreno 619
  only. The 615, 616 and 618 share its settings but weren't tested.
- **Tested.** Two one-minute clips and four minutes of HDR video passed. With the patch switched off, the phone restarted after about
  10 seconds. A test program passed for a render pass, a multiview pass and a barrier on two layers. The rules for lazily
  allocated, shared and implicitly multisampled images weren't tested on a device.

A second patch is [only for xp](#only-for-xp). One fault without a patch here is [below](#faults-without-a-patch-here), and
[a missing device node](../graphics/mesa/turnip-swapchain-out-of-device-memory-dma-heap.md) in a container looks like one.

## llvmpipe and softpipe

| What goes wrong | Where | What the patch changes | State |
|---|---|---|---|
| Firefox's hardware-decoded video falls back to software where EGL runs on softpipe | `sp_screen.c`, `sp_texture.c`, `dri_sw_winsys.c` | Import linear dma-bufs with the stride and offset the caller gives, and map each once. NV12 and P010 are split into one image per plane | Not upstream |
| [`SIGILL` in llvmpipe on ARM64](../graphics/mesa/llvmpipe-sigill-without-sve.md) | `lp_build_fill_mattrs()`; CPUs whose kernel leaves SVE off | Pass `-sve`, `-sve2` and `-sme` to LLVM when the kernel's capability bits are missing | Fixed another way in 26.2.5 and 26.3.0: [`65b4a553`](https://gitlab.freedesktop.org/mesa/mesa/-/commit/65b4a553b3f5), [!45130](https://gitlab.freedesktop.org/mesa/mesa/-/merge_requests/45130) |

The `dri_sw_winsys.c` part is shared with llvmpipe. Unpatched, an import computes its own stride with 64-byte alignment, which shears a
buffer whose rows are longer. Upstream's `SIGILL` fix wasn't run on the affected tablet.

## EGL, Kopper and GBM

| What goes wrong | Where | What the patch changes | State |
|---|---|---|---|
| Xwayland has no GLX acceleration when the GBM device comes from another backend than Mesa's | `platform_drm.c`, `platform_device.c` | EGL rejects such a device. Create a screen on its fd, as the device platform does, and import its buffers as dma-bufs. Window surfaces still need Mesa's backend | Not upstream. Main has reworked this code |
| [Chromium scrolls slowly on X11](../graphics/mesa/chromium-slow-scrolling-x11-kopper-copies.md) | `zink_kopper_acquire_readback()` | Count only reads that a saved copy would serve, before Kopper starts copying every frame | Partly fixed: [`acd939b2`](https://gitlab.freedesktop.org/mesa/mesa/-/commit/acd939b2b3f36637389bd31a174996e3eb32f0f8) (26.2.6, 26.3.0) marks new copies as stale. The counting is not upstream |
| EGL on Kopper offers no RGBA8-first or FP16 configs, so each frame is converted where the display can't take BGRA | `dri_loader_get_cap()`, `dri_fill_in_modes()` | Report both capabilities for EGL's Kopper screens, and list RGBA8 before BGRA8 | Partly fixed: [`68772a4e`](https://gitlab.freedesktop.org/mesa/mesa/-/commit/68772a4e1c7b) (26.3.0) adds RGBA ordering. FP16 and the order of configs are not upstream |
| Crash when the swap interval changes while the driver thread still uses the old swapchain | `zink_kopper.c`, `kopper.c` | Backport of the ten commits of [!44865](https://gitlab.freedesktop.org/mesa/mesa/-/merge_requests/44865), with three additions. It didn't end [Minecraft's crash](../graphics/mesa/zink-random-crash-threaded-context.md), which had another cause | Fixed in 26.3.0. 26.2.5 has all but [`33f0fecc`](https://gitlab.freedesktop.org/mesa/mesa/-/commit/33f0fecca0dd) |

**The three additions** to !44865 are:

- an interval set without a current context takes effect at the next swap;
- queued presents finish before a swapchain is retired;
- the worker drops its last reference only after its fence has signalled.

Whether upstream needs them wasn't established.

**Tested.** Xwayland started with glamor, DRI3 and Present on a GBM device of xp's own. 48 resize and swap checks through GLX passed on
Xclipse 940.

## Not for upstream

**Zink without `VK_KHR_maintenance5`.** Mesa made the extension a requirement on purpose.
[!41444](https://gitlab.freedesktop.org/mesa/mesa/-/merge_requests/41444) used it to simplify buffer views and removed the remaining
checks for it, and [!41729](https://gitlab.freedesktop.org/mesa/mesa/-/merge_requests/41729) added it to Zink's documented requirements.
xp's patch brings the removed paths back, so it isn't a candidate for Mesa. It is described for people who ship Zink on drivers that will never
get the extension, and it has to be carried and rebased by whoever uses it. The lasting fix is a driver that offers the extension.

## Only for xp

- **Advanced blending on Xclipse 940:** samples the render target to reach OpenGL ES 3.2, and relies on promises made by xp's own Vulkan layer.
- **NV12 planes without a modifier on Xclipse:** asks xp's compositor for a plane's exact layout. The driver fault behind it is
  [striped video](../graphics/xclipse/video-green-magenta-stripes.md).
- **[No wait for the GPU before each frame](../graphics/mesa/zink-waits-for-gpu-before-each-frame.md):** clears `implicit_sync` when xp's
  Vulkan layer is present, because that layer passes a fence itself. Mesa 26.2 already exempts Qualcomm's driver, but not Arm's or Samsung's.
- **GBM devices from the system's Mesa:** always treated as foreign, because xp's EGL sits beside Ubuntu's separately built GBM.
- **Turnip's device nodes:** also looks for KGSL and the system dma-heap under `/dev/dri`, where xp puts them for Flatpak.

## Faults without a patch here

**In Mesa:**

| What goes wrong | Where | What is known | State |
|---|---|---|---|
| [White boxes in Firefox's settings](../graphics/adreno/firefox-settings-sidebar-white-rectangles-turnip.md) | Turnip; model not recorded | `TU_DEBUG=nolrz` removes them | Not tested on a newer Mesa |
| [A file descriptor that isn't the driver's is used and closed](../graphics/mali/vkgetmemoryfdkhr-success-without-fd.md) | Zink's two calls of `vkGetMemoryFdKHR`; Arm r44p1 | The driver returns success and writes nothing, and Zink's `fd` is uninitialized. Start it at -1 and check it | Not fixed: 26.2.4 and main have the same code |
| [Discord's icons are solid squares](../graphics/mesa/discord-icons-solid-squares.md) | Threaded context | The driver thread used the previous pass's info after an upload | Fixed in 26.2.0, [!42222](https://gitlab.freedesktop.org/mesa/mesa/-/merge_requests/42222), with a follow-up in 26.2.5 |
| [WebRTC video from a canvas is stuck at 640×360 in Chrome](../graphics/mesa/chrome-webrtc-stuck-at-360p-invalid-linear-modifier.md) | `init_driver_workarounds()`; Arm's and Qualcomm's own drivers | Zink refuses a dma-buf without a modifier unless the driver is on a list. The refusal was deliberate | Fixed in 26.1.0 for Arm, [`d5ce03fa`](https://gitlab.freedesktop.org/mesa/mesa/-/commit/d5ce03fa2119), and in 26.2.0 for Qualcomm, [`0752d8b0`](https://gitlab.freedesktop.org/mesa/mesa/-/commit/0752d8b08d17) |
| [Unigine Heaven is white in Wine](../graphics/mesa/unigine-heaven-white-scene-extension-directive.md) | `00-mesa-defaults.conf`; Zink on PKM110 | The exception names `heaven.exe`, the program was `Heaven.exe`. `allow_glsl_extension_directive_midshader=true` helps | The likely reason, read in source on 2026-12-23 |

**In Mesa or the driver, not known which:**

- [Blender's solid view loses its objects](../graphics/adreno/blender-solid-objects-missing-glthread.md) with glthread, on Zink and Qualcomm's
  512.762.
- [Tessellated shapes are missing](../graphics/mali/tessellation-draws-nothing-zink.md) on Zink and Arm's r44p1 and r54p1. The tessellation fix
  [above](#any-driver) came later and wasn't tried there.

**In a driver, where Zink could avoid it.** xp works around these in its Vulkan layer:

- [Clip distances outside a `gl_PerVertex` block are ignored](../graphics/adreno/clip-planes-ignored-standalone-clipdistance.md), Qualcomm 512.800.
  Zink emits them as separate variables.
- [Firefox is black or garbled with `VK_EXT_extended_dynamic_state` and `VK_EXT_color_write_enable`](../graphics/adreno/firefox-black-garbled-extended-dynamic-state.md),
  Qualcomm 512.762.
- [Pipelines fail when values share a location](../graphics/adreno/pipeline-vk-error-unknown-packed-varyings.md), Qualcomm 512.762 and 512.842.
- [Pipelines fail when two fragment outputs have one name](../graphics/adreno/two-fragment-outputs-same-name-pipeline-fails.md), Qualcomm
  512.762. Zink gives both outputs of dual-source blending the same name.
- [Nothing is drawn with `VK_EXT_extended_dynamic_state`](../graphics/mali/chrome-firefox-black-windows-dynamic-state.md), Arm r38p1.
- [An input read in two pieces with a gap comes out as zeros](../graphics/mali/textures-one-colour-zink-fixed-function.md), Arm r44p1 and r54p1.
- [Zink doesn't start without `nullDescriptor`](../graphics/mali/zink-software-rendering-no-null-descriptor.md), Arm r38p1 and r44p1. Mesa requires it on purpose since 25.2.0.
- [OpenGL ES stops at 2.0 without `VK_EXT_vertex_attribute_divisor`](../graphics/mali/chrome-gpu-process-exits-no-vertex-divisor.md), Arm r44p1.
- [Video frames aren't imported when a plane doesn't start at offset 0](../graphics/mali/video-frames-fail-nonzero-plane-offset.md), Arm r44p1.
- [Chrome's video is white since Mesa 26.2](../graphics/xclipse/chrome-white-video-mesa-26-2.md), Samsung SPAL 25.3.3. Zink now asks for dma-buf alone,
  as Vulkan requires, and the driver then wants dedicated memory.

The crash [in LLVM 22's ARM64 backend](../graphics/mesa/arm64-llvmpipe-stack.md) shows up through llvmpipe and is fixed in LLVM 22.1.5.
