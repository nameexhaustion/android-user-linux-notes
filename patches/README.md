[Field guide](../README.md) › Patches

# Patches

The changes xp makes to other projects, copied from xp by a script: edits made here are overwritten, so open an
issue instead. Where a name or a message has `xp` or `XP_` in it, rename it before you submit the patch.

Each `.series` file lists its patches in the order they apply, with `patch -p1`. In the source named below, with
`P` set to the full path of this folder:

```sh
while read -r f; do patch -p1 < "$P/$f" || break; done < "$P/lkl.series"
QUILT_PATCHES="$P" QUILT_SERIES=lkl.series quilt push -a    # or with quilt
```

A series that applies on top of another needs that one first.

`SHA256SUMS` holds the checksum of every other file here (`sha256sum -c SHA256SUMS`).

- **upstreamable**: Fixes upstream could take.
- **backport**: Fixes already upstream, or xp's own for faults that upstream has since fixed its own way, for the version named.
- **xp-specific**: Changes that need something in xp, an Android app that runs Linux programs.
- **downstream-only**: Changes that undo an upstream choice or touch code upstream has replaced. Don't submit these.

Each patch is under the licence given beside it, that of the files it changes. Most were written with AI help: read the
project's rule on such code, on its page, before you submit one.

## PipeWire

For PipeWire 1.6.12. Order: [pipewire.series](pipewire.series); with checksums: [pipewire.series.json](pipewire.series.json).
The faults, and the project's rule on AI-written code: [project page](../projects/pipewire.md).

| Patch | What it does | Fault | Kind | Licence |
|---|---|---|---|---|
| [bionic-no-gettext](pipewire/bionic-no-gettext.patch) | Builds without gettext on Android; messages stay in English |  | upstreamable | MIT |
| [bionic-data-loop-stop](pipewire/bionic-data-loop-stop.patch) | Stops the data loop without pthread_cancel, which Android lacks |  | upstreamable | MIT |
| [bionic-thread-affinity](pipewire/bionic-thread-affinity.patch) | Sets the CPU affinity by thread ID on Android |  | upstreamable | MIT |
| [android-unversioned-soname](pipewire/android-unversioned-soname.patch) | Builds libpipewire without a version in its name, so that it can ship in an Android app |  | xp-specific | MIT |
| [pulse-stream-ring-1mb](pipewire/pulse-stream-ring-1mb.patch) | Uses 1 MiB instead of 4 MiB for each PulseAudio stream |  | xp-specific | MIT |
| [pulse-send-at-once](pipewire/pulse-send-at-once.patch) | Sends a PulseAudio message at once when nothing is queued |  | upstreamable | MIT |
| [pulse-staged-reads](pipewire/pulse-staged-reads.patch) | Reads several PulseAudio messages with one recv |  | upstreamable | MIT |
| [pulse-upload-whole-sample](pipewire/pulse-upload-whole-sample.patch) | Plays cached samples larger than the stream buffer correctly |  | backport | MIT |
| [user-name-copy](pipewire/user-name-copy.patch) | Keeps a copy of the user name, so a new client can't crash the server | [pipewire-startup-thread](../linux/system/pipewire-startup-thread.md) | upstreamable | MIT |
| [pulse-requested-minreq](pipewire/pulse-requested-minreq.patch) | Publishes the period that a playback client asked for |  | upstreamable | MIT |
| [node-xrun-count](pipewire/node-xrun-count.patch) | Adds functions to read and raise a node's count of missed cycles |  | upstreamable | MIT |
| [pulse-stream-xruns](pipewire/pulse-stream-xruns.patch) | Counts a PulseAudio client's underruns and overruns on its node |  | xp-specific | MIT |
| [pulse-stream-client-format](pipewire/pulse-stream-client-format.patch) | Publishes a PulseAudio client's own sample format and channels |  | upstreamable | MIT |
| [android-embedded-config](pipewire/android-embedded-config.patch) | Lets an Android app pass its folders without environment variables |  | xp-specific | MIT |
| [native-lock-file-no-follow](pipewire/native-lock-file-no-follow.patch) | protocol-native: don't follow a link at the lock file |  | backport | MIT |
| [android-no-follow-runtime-leaves](pipewire/android-no-follow-runtime-leaves.patch) | pulse-server: don't follow links at the PID file and the socket |  | upstreamable | MIT |

## Mesa

For Ubuntu's mesa 26.2.4-1ubuntu1~26.04.1, after its own debian/patches. Order: [mesa.series](mesa.series); with checksums: [mesa.series.json](mesa.series.json).
The faults, and the project's rule on AI-written code: [project page](../projects/mesa.md).

| Patch | What it does | Fault | Kind | Licence |
|---|---|---|---|---|
| [dri-egl-kopper-rgba-fp16](mesa/dri-egl-kopper-rgba-fp16.patch) | dri: offer RGBA and FP16 configs on EGL's kopper screens |  | upstreamable | MIT |
| [dri-egl-kopper-rgba-order](mesa/dri-egl-kopper-rgba-order.patch) | dri: list RGBA8 configs before BGRA8 on EGL's kopper screens |  | upstreamable | MIT |
| [zink-defer-unsampled-attachment-barrier](mesa/zink-defer-unsampled-attachment-barrier.patch) | zink: don't end the render pass for an attachment its shaders don't sample | [webgl-slow-zink-render-pass-per-draw](../graphics/mesa/webgl-slow-zink-render-pass-per-draw.md) | upstreamable | MIT |
| [zink-no-general-layout-on-qualcomm](mesa/zink-no-general-layout-on-qualcomm.patch) | zink: don't use the GENERAL layout for everything on Qualcomm's driver |  | upstreamable | MIT |
| [zink-mode-change-rebinds-pipeline-without-dynamic-topology](mesa/zink-mode-change-rebinds-pipeline-without-dynamic-topology.patch) | zink: look the pipeline up again on a new primitive mode without dynamic topology | [chrome-black-wedges-zink-pipeline](../graphics/mesa/chrome-black-wedges-zink-pipeline.md) | backport | MIT |
| [llvmpipe-no-sve-when-kernel-has-none](mesa/llvmpipe-no-sve-when-kernel-has-none.patch) | llvmpipe: no SVE, SVE2 or SME in JIT code when the kernel doesn't offer them | [llvmpipe-sigill-without-sve](../graphics/mesa/llvmpipe-sigill-without-sve.md) | backport | MIT |
| [zink-clip-distance-and-depth-clamp-on-arm](mesa/zink-clip-distance-and-depth-clamp-on-arm.patch) | zink: offer depth clamp on drivers without VK_EXT_depth_clip_enable |  | upstreamable | MIT |
| [egl-gbm-platform-on-foreign-gbm-devices](mesa/egl-gbm-platform-on-foreign-gbm-devices.patch) | egl: support GBM devices of other backends on the GBM platform |  | upstreamable | MIT |
| [zink-per-vertex-builtins-in-a-block-on-arm](mesa/zink-per-vertex-builtins-in-a-block-on-arm.patch) | zink: put per-vertex built-ins in a block on Arm's driver |  | upstreamable | MIT |
| [zink-static-topology-with-geometry-shaders-on-arm](mesa/zink-static-topology-with-geometry-shaders-on-arm.patch) | zink: fix the topology in pipelines with a geometry shader on Arm's driver |  | upstreamable | MIT |
| [zink-2-10-10-10-vertex-formats-without-driver-support](mesa/zink-2-10-10-10-vertex-formats-without-driver-support.patch) | zink: unpack 2_10_10_10 vertex formats in the shader when the driver can't fetch them |  | upstreamable | MIT |
| [zink-plain-shared-memory-arrays-on-qualcomm](mesa/zink-plain-shared-memory-arrays-on-qualcomm.patch) | zink: use a plain array for shared memory on Qualcomm's driver |  | upstreamable | MIT |
| [zink-read-only-ssbos-before-the-rasterizer](mesa/zink-read-only-ssbos-before-the-rasterizer.patch) | zink: offer read-only storage buffers in vertex, tessellation and geometry shaders |  | upstreamable | MIT |
| [zink-viewport-arrays-without-multi-viewport](mesa/zink-viewport-arrays-without-multi-viewport.patch) | zink: emulate viewport arrays without multiViewport |  | upstreamable | MIT |
| [zink-dual-source-blending-and-framebuffer-fetch-by-tile-image](mesa/zink-dual-source-blending-and-framebuffer-fetch-by-tile-image.patch) | zink: framebuffer fetch and dual-source blending through VK_EXT_shader_tile_image |  | upstreamable | MIT |
| [zink-keep-invalidated-depth-without-rp-tracking-on-qualcomm](mesa/zink-keep-invalidated-depth-without-rp-tracking-on-qualcomm.patch) | zink: keep invalidated depth on Qualcomm's driver without render-pass tracking | [firefox-stale-tiles-zink-norp](../graphics/adreno/firefox-stale-tiles-zink-norp.md) | upstreamable | MIT |
| [zink-10f-11f-11f-vertex-format-without-driver-support](mesa/zink-10f-11f-11f-vertex-format-without-driver-support.patch) | zink: unpack R11G11B10_FLOAT vertices in the shader when the driver can't fetch them |  | upstreamable | MIT |
| [zink-arm-rp-tracking-keeps-depth-and-defers-sampling-barrier](mesa/zink-arm-rp-tracking-keeps-depth-and-defers-sampling-barrier.patch) | zink: keep depth and delay the sampling barrier on Arm's driver | [firefox-page-black-zink-render-pass-tracking](../graphics/mali/firefox-page-black-zink-render-pass-tracking.md) | upstreamable | MIT |
| [zink-cull-distance-in-a-generated-geometry-shader](mesa/zink-cull-distance-in-a-generated-geometry-shader.patch) | zink: emulate cull distances in a geometry shader |  | upstreamable | MIT |
| [zink-l4a4-not-on-r4g4-on-arm](mesa/zink-l4a4-not-on-r4g4-on-arm.patch) | zink: don't use R4G4 for GL_LUMINANCE4_ALPHA4 on Arm's driver | [luminance4-alpha4-swapped](../graphics/mesa/luminance4-alpha4-swapped.md) | upstreamable | MIT |
| [zink-cull-distances-emulated-beside-native-clip-distances](mesa/zink-cull-distances-emulated-beside-native-clip-distances.patch) | zink: emulate cull distances beside native clip distances | [clip-planes-ignored-standalone-clipdistance](../graphics/adreno/clip-planes-ignored-standalone-clipdistance.md) | upstreamable | MIT |
| [tc-renderpass-info-fixes-from-upstream-mr-45852](mesa/tc-renderpass-info-fixes-from-upstream-mr-45852.patch) | gallium/tc: renderpass info fixes from upstream |  | backport | MIT |
| [zink-tc-info-update-after-a-copy-or-blit-from-an-attachment](mesa/zink-tc-info-update-after-a-copy-or-blit-from-an-attachment.patch) | zink: read the renderpass info again after a copy or blit from an attachment |  | upstreamable | MIT |
| [zink-tc-invalidate-hint-not-applied-to-a-pass-zink-ends-early](mesa/zink-tc-invalidate-hint-not-applied-to-a-pass-zink-ends-early.patch) | zink: don't discard an attachment because it is invalidated later in the pass | [zink-repeats-part-of-window](../graphics/mesa/zink-repeats-part-of-window.md) | upstreamable | MIT |
| [zink-kopper-new-readback-copies-are-stale](mesa/zink-kopper-new-readback-copies-are-stale.patch) | zink: mark new swapchain readback copies as stale |  | backport | MIT |
| [zink-kopper-readback-copies-only-after-reads-that-need-one](mesa/zink-kopper-readback-copies-only-after-reads-that-need-one.patch) | zink: make kopper's readback copies only after reads that need one | [chromium-slow-scrolling-x11-kopper-copies](../graphics/mesa/chromium-slow-scrolling-x11-kopper-copies.md) | upstreamable | MIT |
| [zink-reset-store-op-without-tc-info](mesa/zink-reset-store-op-without-tc-info.patch) | zink: set the store operation when there is no renderpass info |  | backport | MIT |
| [zink-reset-unused-rendering-attachments](mesa/zink-reset-unused-rendering-attachments.patch) | zink: reset unused colour attachments before rendering |  | upstreamable | MIT |
| [zink-sampled-advanced-blend-on-xclipse](mesa/zink-sampled-advanced-blend-on-xclipse.patch) | zink: advanced blending on Xclipse 940 by sampling the framebuffer |  | xp-specific | MIT |
| [zink-l4a4-fallback-on-samsung](mesa/zink-l4a4-fallback-on-samsung.patch) | zink: don't use R4G4 for GL_LUMINANCE4_ALPHA4 on Samsung's driver | [luminance4-alpha4-swapped](../graphics/mesa/luminance4-alpha4-swapped.md) | upstreamable | MIT |
| [zink-linear-mipmap-fallback](mesa/zink-linear-mipmap-fallback.patch) | zink: filter mipmap blits in the shader when the format can't |  | upstreamable | MIT |
| [zink-verify-xp-nv12-plane-layout](mesa/zink-verify-xp-nv12-plane-layout.patch) | zink: ask the compositor for the layout of a video plane on Samsung's driver |  | xp-specific | MIT |
| [zink-samsung-video-plane-memory-types](mesa/zink-samsung-video-plane-memory-types.patch) | zink: match memory types when importing a video plane on Samsung's driver |  | upstreamable | MIT |
| [zink-clamp-emulated-fixed-depth-fragment-reference](mesa/zink-clamp-emulated-fixed-depth-fragment-reference.patch) | zink: clamp the shadow reference for emulated fixed-point depth |  | upstreamable | MIT |
| [zink-match-tessellation-interface-components](mesa/zink-match-tessellation-interface-components.patch) | zink: declare tessellation evaluation inputs as the control shader does |  | upstreamable | MIT |
| [zink-bilinear-filtering-on-xclipse](mesa/zink-bilinear-filtering-on-xclipse.patch) | zink: filter 2D textures in the shader on Xclipse when the GPU can't | [linear-filtering-returns-one-texel](../graphics/mesa/linear-filtering-returns-one-texel.md) | upstreamable | MIT |
| [zink-no-implicit-sync-wait-under-xp-vk](mesa/zink-no-implicit-sync-wait-under-xp-vk.patch) | zink: skip the wait before a present when the Vulkan layer synchronizes it | [zink-waits-for-gpu-before-each-frame](../graphics/mesa/zink-waits-for-gpu-before-each-frame.md) | xp-specific | MIT |
| [zink-support-drivers-without-maintenance5](mesa/zink-support-drivers-without-maintenance5.patch) | zink: support drivers without VK_KHR_maintenance5 | [zink-26-2-needs-maintenance5](../graphics/mesa/zink-26-2-needs-maintenance5.md) | downstream-only | MIT |
| [zink-standard-msaa-sample-locations-on-samsung](mesa/zink-standard-msaa-sample-locations-on-samsung.patch) | zink: set the sample-location switch in the pipeline on Samsung's driver |  | upstreamable | MIT |
| [gallium-forward-depth-evaluation-through-wrappers](mesa/gallium-forward-depth-evaluation-through-wrappers.patch) | gallium: forward evaluate_depth_buffer through the threaded and trace contexts |  | upstreamable | MIT |
| [zink-kopper-wsi-fixes-from-upstream](mesa/zink-kopper-wsi-fixes-from-upstream.patch) | zink/kopper: window-system fixes from upstream (!44865), with three additions that upstream lacks |  | backport | MIT |
| [tc-renderpass-info-array-never-moves](mesa/tc-renderpass-info-array-never-moves.patch) | gallium/tc: allocate the renderpass info array once, so that it never moves under the driver | [zink-random-crash-threaded-context](../graphics/mesa/zink-random-crash-threaded-context.md) | upstreamable | MIT |

## Mesa, Ubuntu package only

For Ubuntu's mesa 26.2.4-1ubuntu1~26.04.1, after its own debian/patches, and the mesa series. Order: [mesa-guest.series](mesa-guest.series); with checksums: [mesa-guest.series.json](mesa-guest.series.json).
The faults, and the project's rule on AI-written code: [project page](../projects/mesa.md).

| Patch | What it does | Fault | Kind | Licence |
|---|---|---|---|---|
| [egl-drm-gbm-device-is-foreign-in-the-guest](mesa/egl-drm-gbm-device-is-foreign-in-the-guest.patch) | egl: treat every GBM device as another backend's |  | xp-specific | MIT |

## Mesa, Flatpak build only

For Ubuntu's mesa 26.2.4-1ubuntu1~26.04.1, after its own debian/patches, and the mesa series. Order: [mesa-flatpak.series](mesa-flatpak.series); with checksums: [mesa-flatpak.series.json](mesa-flatpak.series.json).
The faults, and the project's rule on AI-written code: [project page](../projects/mesa.md).

| Patch | What it does | Fault | Kind | Licence |
|---|---|---|---|---|
| [softpipe-dmabuf-import](mesa/softpipe-dmabuf-import.patch) | softpipe: support linear dma-buf imports |  | upstreamable | MIT |

## Turnip

For lfdevs/mesa-for-android-container 406c855703729224ee9eb2cbe9334f687167f99d. Order: [turnip.series](turnip.series); with checksums: [turnip.series.json](turnip.series.json).
The faults, and the project's rule on AI-written code: [project page](../projects/mesa.md).

| Patch | What it does | Fault | Kind | Licence |
|---|---|---|---|---|
| [tu-zero-ubwc-flags-when-an-image-leaves-undefined](mesa/tu-zero-ubwc-flags-when-an-image-leaves-undefined.patch) | tu: zero UBWC flags when an image leaves UNDEFINED, for the Adreno 619 (from virtudude's patch) | [chrome-hdr-video-restarts-phone-adreno-619](../graphics/adreno/chrome-hdr-video-restarts-phone-adreno-619.md) | upstreamable | MIT |

## Turnip, Flatpak build only

For lfdevs/mesa-for-android-container 406c855703729224ee9eb2cbe9334f687167f99d, and the turnip series. Order: [turnip-flatpak.series](turnip-flatpak.series); with checksums: [turnip-flatpak.series.json](turnip-flatpak.series.json).
The faults, and the project's rule on AI-written code: [project page](../projects/mesa.md).

| Patch | What it does | Fault | Kind | Licence |
|---|---|---|---|---|
| [turnip-dri-devices](mesa/turnip-dri-devices.patch) | turnip: also look for KGSL and the dma-heap under /dev/dri |  | xp-specific | MIT |

## Linux Kernel Library

For lkl/linux d0f76a77e8c2ca68bd7d96190b8da09040eab072, after kernel.org's patch-6.12.122.xz. Order: [lkl.series](lkl.series); with checksums: [lkl.series.json](lkl.series.json).
The faults, and the project's rule on AI-written code: [project page](../projects/lkl.md).

| Patch | What it does | Fault | Kind | Licence |
|---|---|---|---|---|
| [virtio-flush](lkl/virtio-flush.patch) | lkl: virtio_blk: offer FLUSH and handle the flush request |  | upstreamable | GPL-2.0-only WITH Linux-syscall-note |
| [root-syncfs](lkl/root-syncfs.patch) | lklfuse: make an fsync of the root directory sync the whole file system |  | xp-specific | GPL-2.0-only |
| [lkl-idle](lkl/lkl-idle.patch) | lkl: park the idle task when nothing runs |  | upstreamable | GPL-2.0-only WITH Linux-syscall-note |
| [blk-mq-idle](lkl/blk-mq-idle.patch) | blk-mq: stop the timeout timer of an idle queue on LKL |  | upstreamable | GPL-2.0-only |
| [mount-ready](lkl/mount-ready.patch) | lklfuse: open the inner file system before the FUSE mount appears |  | upstreamable | GPL-2.0-only |
| [readonly-disk](lkl/readonly-disk.patch) | lkl: virtio_blk: let a disk be read-only |  | upstreamable | GPL-2.0-only AND GPL-2.0-only WITH Linux-syscall-note |
| [ro-fallback](lkl/ro-fallback.patch) | lklfuse: don't write to an NTFS volume with a hibernated Windows on it | [ntfs3-writes-to-hibernated-windows-drive](../linux/file-systems/ntfs3-writes-to-hibernated-windows-drive.md) | downstream-only | GPL-2.0-only |
| [caller-credentials](lkl/caller-credentials.patch) | lklfuse: run each request with the credentials of its caller |  | xp-specific | GPL-2.0-only |
| [lkl-hot-put](lkl/lkl-hot-put.patch) | lkl: keep the host task current for a moment after a host call |  | upstreamable | GPL-2.0-only AND GPL-2.0-only WITH Linux-syscall-note |
| [lklfuse-malloc-arena](lkl/lklfuse-malloc-arena.patch) | lklfuse: use a single malloc arena |  | upstreamable | GPL-2.0-only |
| [lklfuse-memory](lkl/lklfuse-memory.patch) | lklfuse: give LKL 32 MiB of memory by default instead of 64 |  | downstream-only | GPL-2.0-only |
| [lklfuse-writeback](lkl/lklfuse-writeback.patch) | mm: write dirty data back sooner on LKL |  | upstreamable | GPL-2.0-only |
| [lklfuse-jbd2](lkl/lklfuse-jbd2.patch) | jbd2: limit a transaction to an eighth of memory on LKL |  | upstreamable | GPL-2.0-or-later |
| [f2fs-host-tables](lkl/f2fs-host-tables.patch) | f2fs: take the tables that grow with the volume from host memory on LKL |  | upstreamable | GPL-2.0-only |
| [f2fs-dirty-threshold](lkl/f2fs-dirty-threshold.patch) | f2fs: start a checkpoint earlier on LKL |  | upstreamable | GPL-2.0-only |
| [xfs-cil-limit](lkl/xfs-cil-limit.patch) | xfs: limit the log items in memory on LKL |  | upstreamable | GPL-2.0-only |
| [xfs-log-force-reclaim](lkl/xfs-log-force-reclaim.patch) | xfs: write the log when reclaim finds pinned inodes on LKL |  | upstreamable | GPL-2.0-only |
| [xfs-buf-reserve](lkl/xfs-buf-reserve.patch) | xfs: keep a reserve of larger blocks for buffers on LKL |  | downstream-only | GPL-2.0-only |
| [xfs-vmalloc-mayfail](lkl/xfs-vmalloc-mayfail.patch) | xfs: let allocations fail instead of ending LKL |  | upstreamable | GPL-2.0-only |
| [xfs-recovery-memory](lkl/xfs-recovery-memory.patch) | xfs: fail the mount if log recovery needs too much memory on LKL |  | downstream-only | GPL-2.0-only |
| [lklfuse-enomem-exit](lkl/lklfuse-enomem-exit.patch) | lklfuse: let LKL end the process when a mount runs out of memory |  | upstreamable | GPL-2.0-only AND GPL-2.0-only WITH Linux-syscall-note |
| [btrfs-replay-giveup](lkl/btrfs-replay-giveup.patch) | btrfs: end LKL when log replay runs out of memory |  | upstreamable | GPL-2.0-only |
| [lkl-vmalloc-mayfail](lkl/lkl-vmalloc-mayfail.patch) | fs: let large buffers for extended attributes fail on LKL |  | upstreamable | GPL-2.0-only |
| [ntfs3-valid-size](lkl/ntfs3-valid-size.patch) | fs/ntfs3: store the valid size whenever it has changed | [ntfs3-loses-data-on-ntfs-drives](../linux/file-systems/ntfs3-loses-data-on-ntfs-drives.md) | upstreamable | GPL-2.0-only |
| [ntfs3-write-end-valid](lkl/ntfs3-write-end-valid.patch) | fs/ntfs3: raise the valid size in ntfs_write_end() | [ntfs3-loses-data-on-ntfs-drives](../linux/file-systems/ntfs3-loses-data-on-ntfs-drives.md) | downstream-only | GPL-2.0-only |
| [ntfs3-read-across-valid](lkl/ntfs3-read-across-valid.patch) | fs/ntfs3: don't read a block over newer data in the page | [ntfs3-loses-data-on-ntfs-drives](../linux/file-systems/ntfs3-loses-data-on-ntfs-drives.md) | downstream-only | GPL-2.0-only |
| [ntfs3-compress-nommu](lkl/ntfs3-compress-nommu.patch) | fs/ntfs3: read and write compressed files without an MMU |  | upstreamable | GPL-2.0-only |
| [ntfs3-compress-write-dirty](lkl/ntfs3-compress-write-dirty.patch) | fs/ntfs3: mark the inode dirty after a compressed write | [ntfs3-loses-data-on-ntfs-drives](../linux/file-systems/ntfs3-loses-data-on-ntfs-drives.md) | upstreamable | GPL-2.0-only |
| [ntfs3-allocate-zeroout](lkl/ntfs3-allocate-zeroout.patch) | fs/ntfs3: free the clusters whose zeroing failed | [ntfs3-loses-data-on-ntfs-drives](../linux/file-systems/ntfs3-loses-data-on-ntfs-drives.md) | upstreamable | GPL-2.0-only |
| [ntfs3-fsync-wait-lock](lkl/ntfs3-fsync-wait-lock.patch) | fs/ntfs3: let fsync wait for a busy inode | [ntfs3-loses-data-on-ntfs-drives](../linux/file-systems/ntfs3-loses-data-on-ntfs-drives.md) | upstreamable | GPL-2.0-only |
| [ntfs3-compress-write-4g](lkl/ntfs3-compress-write-4g.patch) | fs/ntfs3: write compressed files past 4 GiB in the right place | [ntfs3-loses-data-on-ntfs-drives](../linux/file-systems/ntfs3-loses-data-on-ntfs-drives.md) | backport | GPL-2.0-only |
| [ntfs3-compress-write-error](lkl/ntfs3-compress-write-error.patch) | fs/ntfs3: tell what a failed compressed write has stored | [ntfs3-loses-data-on-ntfs-drives](../linux/file-systems/ntfs3-loses-data-on-ntfs-drives.md) | upstreamable | GPL-2.0-only |
| [ntfs3-compress-host-memory](lkl/ntfs3-compress-host-memory.patch) | fs/ntfs3: take the compression buffers from host memory on LKL |  | upstreamable | GPL-2.0-only |
| [lklfuse-short-write](lkl/lklfuse-short-write.patch) | lklfuse: report how much was stored when a write fails half way |  | upstreamable | GPL-2.0-only |
| [lklfuse-hidden-unlink](lkl/lklfuse-hidden-unlink.patch) | lklfuse: remove .fuse_hidden files, and sync before a stop | [fuse-hidden-files-stay-after-deleting-open-file](../linux/file-systems/fuse-hidden-files-stay-after-deleting-open-file.md) | upstreamable | GPL-2.0-only |
| [ntfs3-attr-frame-alloc](lkl/ntfs3-attr-frame-alloc.patch) | fs/ntfs3: allocate a unit of a sparse file completely | [ntfs3-loses-data-on-ntfs-drives](../linux/file-systems/ntfs3-loses-data-on-ntfs-drives.md) | upstreamable | GPL-2.0-only |
| [ntfs3-attr-frame-partial](lkl/ntfs3-attr-frame-partial.patch) | fs/ntfs3: keep the data of a partly allocated unit in a sparse file | [ntfs3-loses-data-on-ntfs-drives](../linux/file-systems/ntfs3-loses-data-on-ntfs-drives.md) | upstreamable | GPL-2.0-only |
| [ntfs3-punch-small](lkl/ntfs3-punch-small.patch) | fs/ntfs3: zero small holes too | [ntfs3-loses-data-on-ntfs-drives](../linux/file-systems/ntfs3-loses-data-on-ntfs-drives.md) | upstreamable | GPL-2.0-only |
| [ntfs3-set-size-flags](lkl/ntfs3-set-size-flags.patch) | fs/ntfs3: read the attribute's flags before the record changes | [ntfs3-loses-data-on-ntfs-drives](../linux/file-systems/ntfs3-loses-data-on-ntfs-drives.md) | upstreamable | GPL-2.0-only |
| [ntfs3-host-run-tables](lkl/ntfs3-host-run-tables.patch) | fs/ntfs3: take large run lists from host memory on LKL |  | upstreamable | GPL-2.0-only |
| [lklfuse-mem-retry](lkl/lklfuse-mem-retry.patch) | lklfuse: try a mount again with 128 MiB when memory runs out |  | downstream-only | GPL-2.0-only |
| [ntfs3-errors-told](lkl/ntfs3-errors-told.patch) | fs/ntfs3: report errors when a directory is read | [ntfs3-loses-data-on-ntfs-drives](../linux/file-systems/ntfs3-loses-data-on-ntfs-drives.md) | upstreamable | GPL-2.0-only |
| [ntfs3-truncate-error](lkl/ntfs3-truncate-error.patch) | fs/ntfs3: correct the sizes after a failed truncate | [ntfs3-loses-data-on-ntfs-drives](../linux/file-systems/ntfs3-loses-data-on-ntfs-drives.md) | upstreamable | GPL-2.0-only |
| [ntfs3-index-error](lkl/ntfs3-index-error.patch) | fs/ntfs3: don't lose names when a directory can't grow |  | upstreamable | GPL-2.0-only |
| [fat-release-no-sleep](lkl/fat-release-no-sleep.patch) | fat: don't sleep when a file is closed with the 'flush' option | [copying-many-files-to-usb-stick-slow-vfat-flush](../linux/file-systems/copying-many-files-to-usb-stick-slow-vfat-flush.md) | downstream-only | GPL-2.0-only |
| [fat-flush-isync](lkl/fat-flush-isync.patch) | fat: serialize flush-on-close writeback with I_SYNC |  | backport | GPL-2.0-only |
| [btrfs-dirty-metadata-limit](lkl/btrfs-dirty-metadata-limit.patch) | btrfs: write dirty metadata back earlier on LKL |  | upstreamable | GPL-2.0-only |
| [ntfs3-truncate-keeps-data](lkl/ntfs3-truncate-keeps-data.patch) | fs/ntfs3: keep the data of a file when shortening it fails | [ntfs3-loses-data-on-ntfs-drives](../linux/file-systems/ntfs3-loses-data-on-ntfs-drives.md) | upstreamable | GPL-2.0-only |
| [ntfs3-run-warn-host](lkl/ntfs3-run-warn-host.patch) | fs/ntfs3: don't warn about large run lists on LKL |  | upstreamable | GPL-2.0-only |
| [ntfs3-attr-list-host](lkl/ntfs3-attr-list-host.patch) | fs/ntfs3: take large attribute lists from host memory on LKL |  | upstreamable | GPL-2.0-only |
| [lklfuse-readdir-rewind](lkl/lklfuse-readdir-rewind.patch) | lklfuse: start over when a directory is read from offset 0 |  | upstreamable | GPL-2.0-only |
| [lklfuse-open-excl](lkl/lklfuse-open-excl.patch) | lklfuse: pass O_EXCL on when a file is created |  | upstreamable | GPL-2.0-only |
| [lklfuse-fileid](lkl/lklfuse-fileid.patch) | lklfuse: tell the client which names belong to the same file |  | xp-specific | GPL-2.0-only |
| [ntfs3-compress-write-zero](lkl/ntfs3-compress-write-zero.patch) | fs/ntfs3: zero a frame that isn't up to date before a compressed write | [ntfs3-loses-data-on-ntfs-drives](../linux/file-systems/ntfs3-loses-data-on-ntfs-drives.md) | upstreamable | GPL-2.0-only |
| [ntfs3-compress-write-undo](lkl/ntfs3-compress-write-undo.patch) | fs/ntfs3: undo a compressed write that runs out of space | [ntfs3-loses-data-on-ntfs-drives](../linux/file-systems/ntfs3-loses-data-on-ntfs-drives.md) | upstreamable | GPL-2.0-only |
| [ntfs3-run-unpack-sparse](lkl/ntfs3-run-unpack-sparse.patch) | fs/ntfs3: keep a hole when a run is loaded from its middle | [ntfs3-loses-data-on-ntfs-drives](../linux/file-systems/ntfs3-loses-data-on-ntfs-drives.md) | upstreamable | GPL-2.0-only |
| [ntfs3-attr-frame-undo](lkl/ntfs3-attr-frame-undo.patch) | fs/ntfs3: repack only the changed segment when undoing an allocation | [ntfs3-loses-data-on-ntfs-drives](../linux/file-systems/ntfs3-loses-data-on-ntfs-drives.md) | upstreamable | GPL-2.0-only |
| [ntfs3-fallocate-grown](lkl/ntfs3-fallocate-grown.patch) | fs/ntfs3: set the size back when fallocate fails | [ntfs3-loses-data-on-ntfs-drives](../linux/file-systems/ntfs3-loses-data-on-ntfs-drives.md) | upstreamable | GPL-2.0-only |
| [ntfs3-allocate-undo-length](lkl/ntfs3-allocate-undo-length.patch) | fs/ntfs3: free only the clusters that were found | [ntfs3-loses-data-on-ntfs-drives](../linux/file-systems/ntfs3-loses-data-on-ntfs-drives.md) | upstreamable | GPL-2.0-only |
| [ntfs3-compress-read-valid](lkl/ntfs3-compress-read-valid.patch) | fs/ntfs3: read zeros past the valid size of a stored frame | [ntfs3-loses-data-on-ntfs-drives](../linux/file-systems/ntfs3-loses-data-on-ntfs-drives.md) | upstreamable | GPL-2.0-only |
| [ntfs3-attr-frame-segment](lkl/ntfs3-attr-frame-segment.patch) | fs/ntfs3: repack the right part of a sparse file's mapping | [ntfs3-loses-data-on-ntfs-drives](../linux/file-systems/ntfs3-loses-data-on-ntfs-drives.md) | upstreamable | GPL-2.0-only |
| [udf-extend-empty-indirect](lkl/udf-extend-empty-indirect.patch) | udf: find the last extent before an empty indirect one | [udf-loses-data-written-after-growing-file](../linux/file-systems/udf-loses-data-written-after-growing-file.md) | upstreamable | GPL-2.0-only |
| [lkl-nommu-gup-pin](lkl/lkl-nommu-gup-pin.patch) | mm: know the zero page without an MMU |  | backport | GPL-2.0-only |
| [lkl-nommu-fault-in](lkl/lkl-nommu-fault-in.patch) | mm/gup: don't call fixup_user_fault() without an MMU |  | upstreamable | GPL-2.0-only |
| [lklfuse-odirect](lkl/lklfuse-odirect.patch) | lklfuse: make O_DIRECT work |  | upstreamable | GPL-2.0-only |
| [lkl-ring-buffer-header](lkl/lkl-ring-buffer-header.patch) | lkl: generate asm/ring_buffer.h |  | upstreamable | GPL-2.0-only |
| [ntfs3-compress-readahead](lkl/ntfs3-compress-readahead.patch) | fs/ntfs3: set readahead for compressed files again | [ntfs3-loses-data-on-ntfs-drives](../linux/file-systems/ntfs3-loses-data-on-ntfs-drives.md) | upstreamable | GPL-2.0-only |
| [ntfs3-compress-write-blocks](lkl/ntfs3-compress-write-blocks.patch) | fs/ntfs3: mark only the written blocks dirty in a compressed write | [ntfs3-loses-data-on-ntfs-drives](../linux/file-systems/ntfs3-loses-data-on-ntfs-drives.md) | upstreamable | GPL-2.0-only |
| [ntfs3-root-replace-dirty](lkl/ntfs3-root-replace-dirty.patch) | fs/ntfs3: mark the record when an index root entry is replaced | [ntfs3-loses-data-on-ntfs-drives](../linux/file-systems/ntfs3-loses-data-on-ntfs-drives.md) | upstreamable | GPL-2.0-only |
| [ntfs3-zeroout-cache](lkl/ntfs3-zeroout-cache.patch) | fs/ntfs3: drop cached device pages over zeroed clusters | [ntfs3-loses-data-on-ntfs-drives](../linux/file-systems/ntfs3-loses-data-on-ntfs-drives.md) | upstreamable | GPL-2.0-only |
| [ntfs3-wof-cache](lkl/ntfs3-wof-cache.patch) | fs/ntfs3: write out decompressed data before the file is written past the cache | [ntfs3-loses-data-on-ntfs-drives](../linux/file-systems/ntfs3-loses-data-on-ntfs-drives.md) | upstreamable | GPL-2.0-only |
| [ntfs3-fsync-dirty-flag](lkl/ntfs3-fsync-dirty-flag.patch) | fs/ntfs3: do not mark the volume clean in fsync | [ntfs3-loses-data-on-ntfs-drives](../linux/file-systems/ntfs3-loses-data-on-ntfs-drives.md) | upstreamable | GPL-2.0-only |
| [ntfs3-resident-aops](lkl/ntfs3-resident-aops.patch) | fs/ntfs3: switch the address space operations of small files too | [ntfs3-loses-data-on-ntfs-drives](../linux/file-systems/ntfs3-loses-data-on-ntfs-drives.md) | downstream-only | GPL-2.0-only |
| [ntfs3-fsync-wait-size](lkl/ntfs3-fsync-wait-size.patch) | fs/ntfs3: wait for the inode in fdatasync too | [ntfs3-loses-data-on-ntfs-drives](../linux/file-systems/ntfs3-loses-data-on-ntfs-drives.md) | upstreamable | GPL-2.0-only |
| [ntfs3-wof-tail](lkl/ntfs3-wof-tail.patch) | fs/ntfs3: write a CompactOS file's last frame only up to its clusters | [ntfs3-loses-data-on-ntfs-drives](../linux/file-systems/ntfs3-loses-data-on-ntfs-drives.md) | upstreamable | GPL-2.0-only |
| [ntfs3-index-root-move](lkl/ntfs3-index-root-move.patch) | fs/ntfs3: don't empty a directory when its entries move out of the MFT record | [ntfs3-loses-data-on-ntfs-drives](../linux/file-systems/ntfs3-loses-data-on-ntfs-drives.md) | upstreamable | GPL-2.0-only |
| [ntfs3-write-run-no-read](lkl/ntfs3-write-run-no-read.patch) | fs/ntfs3: don't read what a compressed write is about to replace | [ntfs3-loses-data-on-ntfs-drives](../linux/file-systems/ntfs3-loses-data-on-ntfs-drives.md) | upstreamable | GPL-2.0-only |
| [ntfs3-set-flags-empty-run](lkl/ntfs3-set-flags-empty-run.patch) | fs/ntfs3: empty the run list when an empty file becomes sparse or compressed | [ntfs3-loses-data-on-ntfs-drives](../linux/file-systems/ntfs3-loses-data-on-ntfs-drives.md) | upstreamable | GPL-2.0-only |
| [ntfs3-name-write-record](lkl/ntfs3-name-write-record.patch) | fs/ntfs3: write a file's record when its name is added to a directory | [ntfs3-loses-data-on-ntfs-drives](../linux/file-systems/ntfs3-loses-data-on-ntfs-drives.md) | upstreamable | GPL-2.0-only |
| [ntfs3-zero-past-eof](lkl/ntfs3-zero-past-eof.patch) | fs/ntfs3: don't zero pages past the end of the file | [ntfs3-loses-data-on-ntfs-drives](../linux/file-systems/ntfs3-loses-data-on-ntfs-drives.md) | backport | GPL-2.0-only |
