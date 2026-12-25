---
devices: [TB710FU]
component: Mesa llvmpipe (LLVM target selection on ARM64)
status: fixed-upstream
fixed_in: "Mesa 26.2.5 and 26.3.0 (commit 65b4a553b, !45130)"
---

# Firefox's hardware video stops with SIGILL in llvmpipe on ARM64

▤ Lenovo TB710FU · Android 16 · Snapdragon 8 Gen 3 (Cortex-X4, A720, A520)

- **Symptom:** Firefox plays a video with hardware decoding for a few seconds. Then its decoder process
  dies with `SIGILL` and playback continues in software.
- **Cause:** llvmpipe tells LLVM only the CPU's name. That name implies vector instructions (SVE) that
  this kernel leaves switched off, so the compiled code can't run.
- **Fix:** fixed upstream. Update Mesa to 26.2.5 or later.

## What to do

1. Update the Mesa that Firefox loads to 26.2.5 or later.
2. If you maintain an older Mesa, backport
   [the upstream fix](https://gitlab.freedesktop.org/mesa/mesa/-/merge_requests/45130). It makes llvmpipe
   ask LLVM for the host's CPU features on ARM64 too.
3. As an alternative for an older Mesa, check the kernel's capability bits in llvmpipe's
   `lp_build_fill_mattrs`, and pass LLVM the matching flag for each one that is missing:

   | Missing bit | In | Flag |
   |---|---|---|
   | `HWCAP_SVE` | `AT_HWCAP` | `-sve` |
   | `HWCAP2_SVE2` | `AT_HWCAP2` | `-sve2` |
   | `HWCAP2_SME` | `AT_HWCAP2` | `-sme` |

   The kernel's [ARM64 documentation](https://docs.kernel.org/arch/arm64/elf_hwcaps.html) describes the
   bits.

4. If you can't change the Mesa in use, as with a Flatpak runtime, the sandbox can show programs another `/proc/cpuinfo`. Replace each
   `CPU part` with a similar core that never had SVE:

   | Core | `CPU part` | Shown instead |
   |---|---|---|
   | Cortex-X4 | `0xd82` | `0xd44` (Cortex-X1) |
   | Cortex-A720 | `0xd81` | `0xd41` (Cortex-A78) |
   | Cortex-A520 | `0xd80` | `0xd05` (Cortex-A55) |

   Do it only where the kernel reports no SVE. GTK apps from Flathub that used the runtime's software Vulkan driver died with
   `SIGILL` on the TB710FU and drew their windows with this in place. To try it, mount a changed copy over `/proc/cpuinfo` inside
   `unshare -rm`.

The same applies to any program that compiles code at run time: ask for the features as well as the CPU
name.

## How to check

Look for `sve` in the `Features` line of `/proc/cpuinfo`. If a core such as Cortex-X4 or A720 doesn't
list it, a compiler that goes by the name alone can produce code that won't run.

Two similar failures need other fixes:

| What you see | Cause |
|---|---|
| MP4 playback never starts, with `NS_ERROR_DOM_MEDIA_METADATA_ERR` | [A codec library is missing](../../linux/apps/firefox-mp4-metadata-error-libavcodec-missing.md). Installing `libavcodec62` fixed it here. |
| A segmentation fault while a graphics context is created | [LLVM 22's stack use](arm64-llvmpipe-stack.md) |

## Details

Firefox decodes video in a separate process, which could not reach the GPU here. Its graphics context
therefore used [llvmpipe](https://docs.mesa3d.org/drivers/llvmpipe.html), Mesa's software renderer, even
though the video itself was decoded in hardware.

xp patched its older Mesa with the capability check above. With it, H.264, HEVC and 4K H.264 clips stayed
in hardware to the end and nothing crashed.

LLVM and GCC also derive the missing features from the `Features` line, so a caller that asks for the
host's features is safe. On a different CPU, with SVE and SME hidden, code from llvmlite, Clang, GCC,
OpenBLAS and OpenJDK avoided them. Only callers that pass a bare CPU name are at risk.

## Tested on

- ▤ TB710FU, Firefox on Ubuntu, before and after xp's own change. The upstream fix was not tested there.
  It works differently: it relies on the features LLVM reads from the system, not on the capability bits.
- The survey of other programs simulated the missing features and covers only the programs named.

## References

- Mesa commit `65b4a553b`, from [!45130](https://gitlab.freedesktop.org/mesa/mesa/-/merge_requests/45130),
  fixes [issue 13314](https://gitlab.freedesktop.org/mesa/mesa/-/work_items/13314). Its message names the
  same fault on another chip, SM8550, whose Cortex-X3 runs without SVE.

**Patches from xp:** [llvmpipe-no-sve-when-kernel-has-none](<../../patches/mesa/llvmpipe-no-sve-when-kernel-has-none.patch>)

**Also searched as:** AArch64 · illegal instruction · MediaSupervisor · getauxval
