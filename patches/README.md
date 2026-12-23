[Field guide](../README.md) › Patches

# Patches

The changes xp makes to other projects, copied from xp by a script: edits made here are overwritten, so open an
issue instead. Each patch applies with `patch -p1` in its series' order. Where a name or a message has `xp` or `XP_` in it,
rename it before you submit the patch.

- **upstreamable** (`1-upstreamable/`): Fixes upstream could take.
- **backport** (`2-backports/`): Fixes already upstream, or xp's own for faults that upstream has since fixed its own way, for the version named.
- **xp-specific** (`3-xp-specific/`): Changes that need something in xp, an Android app that runs Linux programs.
- **downstream-only** (`4-downstream-only/`): Changes that undo an upstream choice or touch code upstream has replaced. Don't submit these.

Each patch is under the licence given beside it, that of the files it changes. Most were written with AI help: read the
project's rule on such code, on its page, before you submit one.

## PipeWire

For PipeWire 1.6.12. Order and checksums: [pipewire.series.json](pipewire.series.json).
The faults, and the project's rule on AI-written code: [project page](../projects/pipewire.md).

| Patch | What it does | Kind | Licence |
|---|---|---|---|
| [bionic-no-gettext](1-upstreamable/pipewire/bionic-no-gettext.patch) | Builds without gettext on Android; messages stay in English | upstreamable | MIT |
| [bionic-data-loop-stop](1-upstreamable/pipewire/bionic-data-loop-stop.patch) | Stops the data loop without pthread_cancel, which Android lacks | upstreamable | MIT |
| [bionic-thread-affinity](1-upstreamable/pipewire/bionic-thread-affinity.patch) | Sets the CPU affinity by thread ID on Android | upstreamable | MIT |
| [android-unversioned-soname](3-xp-specific/pipewire/android-unversioned-soname.patch) | Builds libpipewire without a version in its name, so that it can ship in an Android app | xp-specific | MIT |
| [pulse-stream-ring-1mb](3-xp-specific/pipewire/pulse-stream-ring-1mb.patch) | Uses 1 MiB instead of 4 MiB for each PulseAudio stream | xp-specific | MIT |
| [pulse-send-at-once](1-upstreamable/pipewire/pulse-send-at-once.patch) | Sends a PulseAudio message at once when nothing is queued | upstreamable | MIT |
| [pulse-staged-reads](1-upstreamable/pipewire/pulse-staged-reads.patch) | Reads several PulseAudio messages with one recv | upstreamable | MIT |
| [pulse-upload-whole-sample](2-backports/pipewire/pulse-upload-whole-sample.patch) | Plays cached samples larger than the stream buffer correctly | backport | MIT |
| [user-name-copy](1-upstreamable/pipewire/user-name-copy.patch) | Keeps a copy of the user name, so a new client can't crash the server | upstreamable | MIT |
| [pulse-requested-minreq](1-upstreamable/pipewire/pulse-requested-minreq.patch) | Publishes the period that a playback client asked for | upstreamable | MIT |
| [node-xrun-count](1-upstreamable/pipewire/node-xrun-count.patch) | Adds functions to read and raise a node's count of missed cycles | upstreamable | MIT |
| [pulse-stream-xruns](3-xp-specific/pipewire/pulse-stream-xruns.patch) | Counts a PulseAudio client's underruns and overruns on its node | xp-specific | MIT |
| [pulse-stream-client-format](1-upstreamable/pipewire/pulse-stream-client-format.patch) | Publishes a PulseAudio client's own sample format and channels | upstreamable | MIT |
| [android-embedded-config](3-xp-specific/pipewire/android-embedded-config.patch) | Lets an Android app pass its folders without environment variables | xp-specific | MIT |
| [native-lock-file-no-follow](2-backports/pipewire/native-lock-file-no-follow.patch) | protocol-native: don't follow a link at the lock file | backport | MIT |
| [android-no-follow-runtime-leaves](1-upstreamable/pipewire/android-no-follow-runtime-leaves.patch) | pulse-server: don't follow links at the PID file and the socket | upstreamable | MIT |

## Mesa

For Ubuntu's mesa 26.2.4-1ubuntu1~26.04.1, after its own debian/patches. Order and checksums: [mesa.series.json](mesa.series.json).
The faults, and the project's rule on AI-written code: [project page](../projects/mesa.md).

| Patch | What it does | Kind | Licence |
|---|---|---|---|
| [dri-egl-kopper-rgba-fp16](1-upstreamable/mesa/dri-egl-kopper-rgba-fp16.patch) | dri: offer RGBA and FP16 configs on EGL's kopper screens | upstreamable | MIT |
| [dri-egl-kopper-rgba-order](1-upstreamable/mesa/dri-egl-kopper-rgba-order.patch) | dri: list RGBA8 configs before BGRA8 on EGL's kopper screens | upstreamable | MIT |
| [zink-defer-unsampled-attachment-barrier](1-upstreamable/mesa/zink-defer-unsampled-attachment-barrier.patch) | zink: don't end the render pass for an attachment its shaders don't sample | upstreamable | MIT |
| [zink-no-general-layout-on-qualcomm](1-upstreamable/mesa/zink-no-general-layout-on-qualcomm.patch) | zink: don't use the GENERAL layout for everything on Qualcomm's driver | upstreamable | MIT |
| [zink-mode-change-rebinds-pipeline-without-dynamic-topology](2-backports/mesa/zink-mode-change-rebinds-pipeline-without-dynamic-topology.patch) | zink: look the pipeline up again on a new primitive mode without dynamic topology | backport | MIT |
| [llvmpipe-no-sve-when-kernel-has-none](2-backports/mesa/llvmpipe-no-sve-when-kernel-has-none.patch) | llvmpipe: no SVE, SVE2 or SME in JIT code when the kernel doesn't offer them | backport | MIT |
| [zink-clip-distance-and-depth-clamp-on-arm](1-upstreamable/mesa/zink-clip-distance-and-depth-clamp-on-arm.patch) | zink: offer depth clamp on drivers without VK_EXT_depth_clip_enable | upstreamable | MIT |
| [egl-gbm-platform-on-foreign-gbm-devices](1-upstreamable/mesa/egl-gbm-platform-on-foreign-gbm-devices.patch) | egl: support GBM devices of other backends on the GBM platform | upstreamable | MIT |
| [zink-per-vertex-builtins-in-a-block-on-arm](1-upstreamable/mesa/zink-per-vertex-builtins-in-a-block-on-arm.patch) | zink: put per-vertex built-ins in a block on Arm's driver | upstreamable | MIT |
| [zink-static-topology-with-geometry-shaders-on-arm](1-upstreamable/mesa/zink-static-topology-with-geometry-shaders-on-arm.patch) | zink: fix the topology in pipelines with a geometry shader on Arm's driver | upstreamable | MIT |
| [zink-2-10-10-10-vertex-formats-without-driver-support](1-upstreamable/mesa/zink-2-10-10-10-vertex-formats-without-driver-support.patch) | zink: unpack 2_10_10_10 vertex formats in the shader when the driver can't fetch them | upstreamable | MIT |
| [zink-plain-shared-memory-arrays-on-qualcomm](1-upstreamable/mesa/zink-plain-shared-memory-arrays-on-qualcomm.patch) | zink: use a plain array for shared memory on Qualcomm's driver | upstreamable | MIT |
| [zink-read-only-ssbos-before-the-rasterizer](1-upstreamable/mesa/zink-read-only-ssbos-before-the-rasterizer.patch) | zink: offer read-only storage buffers in vertex, tessellation and geometry shaders | upstreamable | MIT |
| [zink-viewport-arrays-without-multi-viewport](1-upstreamable/mesa/zink-viewport-arrays-without-multi-viewport.patch) | zink: emulate viewport arrays without multiViewport | upstreamable | MIT |
| [zink-dual-source-blending-and-framebuffer-fetch-by-tile-image](1-upstreamable/mesa/zink-dual-source-blending-and-framebuffer-fetch-by-tile-image.patch) | zink: framebuffer fetch and dual-source blending through VK_EXT_shader_tile_image | upstreamable | MIT |
| [zink-keep-invalidated-depth-without-rp-tracking-on-qualcomm](1-upstreamable/mesa/zink-keep-invalidated-depth-without-rp-tracking-on-qualcomm.patch) | zink: keep invalidated depth on Qualcomm's driver without render-pass tracking | upstreamable | MIT |
| [zink-10f-11f-11f-vertex-format-without-driver-support](1-upstreamable/mesa/zink-10f-11f-11f-vertex-format-without-driver-support.patch) | zink: unpack R11G11B10_FLOAT vertices in the shader when the driver can't fetch them | upstreamable | MIT |
| [zink-arm-rp-tracking-keeps-depth-and-defers-sampling-barrier](1-upstreamable/mesa/zink-arm-rp-tracking-keeps-depth-and-defers-sampling-barrier.patch) | zink: keep depth and delay the sampling barrier on Arm's driver | upstreamable | MIT |
| [zink-cull-distance-in-a-generated-geometry-shader](1-upstreamable/mesa/zink-cull-distance-in-a-generated-geometry-shader.patch) | zink: emulate cull distances in a geometry shader | upstreamable | MIT |
| [zink-l4a4-not-on-r4g4-on-arm](1-upstreamable/mesa/zink-l4a4-not-on-r4g4-on-arm.patch) | zink: don't use R4G4 for GL_LUMINANCE4_ALPHA4 on Arm's driver | upstreamable | MIT |
| [zink-cull-distances-emulated-beside-native-clip-distances](1-upstreamable/mesa/zink-cull-distances-emulated-beside-native-clip-distances.patch) | zink: emulate cull distances beside native clip distances | upstreamable | MIT |
| [tc-renderpass-info-fixes-from-upstream-mr-45852](2-backports/mesa/tc-renderpass-info-fixes-from-upstream-mr-45852.patch) | gallium/tc: renderpass info fixes from upstream | backport | MIT |
| [zink-tc-info-update-after-a-copy-or-blit-from-an-attachment](1-upstreamable/mesa/zink-tc-info-update-after-a-copy-or-blit-from-an-attachment.patch) | zink: read the renderpass info again after a copy or blit from an attachment | upstreamable | MIT |
| [zink-tc-invalidate-hint-not-applied-to-a-pass-zink-ends-early](1-upstreamable/mesa/zink-tc-invalidate-hint-not-applied-to-a-pass-zink-ends-early.patch) | zink: don't discard an attachment because it is invalidated later in the pass | upstreamable | MIT |
| [zink-kopper-new-readback-copies-are-stale](2-backports/mesa/zink-kopper-new-readback-copies-are-stale.patch) | zink: mark new swapchain readback copies as stale | backport | MIT |
| [zink-kopper-readback-copies-only-after-reads-that-need-one](1-upstreamable/mesa/zink-kopper-readback-copies-only-after-reads-that-need-one.patch) | zink: make kopper's readback copies only after reads that need one | upstreamable | MIT |
| [zink-reset-store-op-without-tc-info](2-backports/mesa/zink-reset-store-op-without-tc-info.patch) | zink: set the store operation when there is no renderpass info | backport | MIT |
| [zink-reset-unused-rendering-attachments](1-upstreamable/mesa/zink-reset-unused-rendering-attachments.patch) | zink: reset unused colour attachments before rendering | upstreamable | MIT |
| [zink-sampled-advanced-blend-on-xclipse](3-xp-specific/mesa/zink-sampled-advanced-blend-on-xclipse.patch) | zink: advanced blending on Xclipse 940 by sampling the framebuffer | xp-specific | MIT |
| [zink-l4a4-fallback-on-samsung](1-upstreamable/mesa/zink-l4a4-fallback-on-samsung.patch) | zink: don't use R4G4 for GL_LUMINANCE4_ALPHA4 on Samsung's driver | upstreamable | MIT |
| [zink-linear-mipmap-fallback](1-upstreamable/mesa/zink-linear-mipmap-fallback.patch) | zink: filter mipmap blits in the shader when the format can't | upstreamable | MIT |
| [zink-verify-xp-nv12-plane-layout](3-xp-specific/mesa/zink-verify-xp-nv12-plane-layout.patch) | zink: ask the compositor for the layout of a video plane on Samsung's driver | xp-specific | MIT |
| [zink-samsung-video-plane-memory-types](1-upstreamable/mesa/zink-samsung-video-plane-memory-types.patch) | zink: match memory types when importing a video plane on Samsung's driver | upstreamable | MIT |
| [zink-clamp-emulated-fixed-depth-fragment-reference](1-upstreamable/mesa/zink-clamp-emulated-fixed-depth-fragment-reference.patch) | zink: clamp the shadow reference for emulated fixed-point depth | upstreamable | MIT |
| [zink-match-tessellation-interface-components](1-upstreamable/mesa/zink-match-tessellation-interface-components.patch) | zink: declare tessellation evaluation inputs as the control shader does | upstreamable | MIT |
| [zink-bilinear-filtering-on-xclipse](1-upstreamable/mesa/zink-bilinear-filtering-on-xclipse.patch) | zink: filter 2D textures in the shader on Xclipse when the GPU can't | upstreamable | MIT |
| [zink-no-implicit-sync-wait-under-xp-vk](3-xp-specific/mesa/zink-no-implicit-sync-wait-under-xp-vk.patch) | zink: skip the wait before a present when the Vulkan layer synchronizes it | xp-specific | MIT |
| [zink-support-drivers-without-maintenance5](4-downstream-only/mesa/zink-support-drivers-without-maintenance5.patch) | zink: support drivers without VK_KHR_maintenance5 | downstream-only | MIT |
| [zink-standard-msaa-sample-locations-on-samsung](1-upstreamable/mesa/zink-standard-msaa-sample-locations-on-samsung.patch) | zink: set the sample-location switch in the pipeline on Samsung's driver | upstreamable | MIT |
| [gallium-forward-depth-evaluation-through-wrappers](1-upstreamable/mesa/gallium-forward-depth-evaluation-through-wrappers.patch) | gallium: forward evaluate_depth_buffer through the threaded and trace contexts | upstreamable | MIT |
| [zink-kopper-wsi-fixes-from-upstream](2-backports/mesa/zink-kopper-wsi-fixes-from-upstream.patch) | zink/kopper: window-system fixes from upstream (!44865), with three additions that upstream lacks | backport | MIT |
| [tc-renderpass-info-array-never-moves](1-upstreamable/mesa/tc-renderpass-info-array-never-moves.patch) | gallium/tc: allocate the renderpass info array once, so that it never moves under the driver | upstreamable | MIT |

## Mesa, Ubuntu package only

For Ubuntu's mesa 26.2.4-1ubuntu1~26.04.1, after its own debian/patches, and the mesa series. Order and checksums: [mesa-guest.series.json](mesa-guest.series.json).
The faults, and the project's rule on AI-written code: [project page](../projects/mesa.md).

| Patch | What it does | Kind | Licence |
|---|---|---|---|
| [egl-drm-gbm-device-is-foreign-in-the-guest](3-xp-specific/mesa/egl-drm-gbm-device-is-foreign-in-the-guest.patch) | egl: treat every GBM device as another backend's | xp-specific | MIT |

## Mesa, Flatpak build only

For Ubuntu's mesa 26.2.4-1ubuntu1~26.04.1, after its own debian/patches, and the mesa series. Order and checksums: [mesa-flatpak.series.json](mesa-flatpak.series.json).
The faults, and the project's rule on AI-written code: [project page](../projects/mesa.md).

| Patch | What it does | Kind | Licence |
|---|---|---|---|
| [softpipe-dmabuf-import](1-upstreamable/mesa/softpipe-dmabuf-import.patch) | softpipe: support linear dma-buf imports | upstreamable | MIT |

## Turnip

For lfdevs/mesa-for-android-container 406c855703729224ee9eb2cbe9334f687167f99d. Order and checksums: [turnip.series.json](turnip.series.json).
The faults, and the project's rule on AI-written code: [project page](../projects/mesa.md).

| Patch | What it does | Kind | Licence |
|---|---|---|---|
| [tu-zero-ubwc-flags-when-an-image-leaves-undefined](1-upstreamable/mesa/tu-zero-ubwc-flags-when-an-image-leaves-undefined.patch) | tu: zero UBWC flags when an image leaves UNDEFINED, for the Adreno 619 (from virtudude's patch) | upstreamable | MIT |

## Turnip, Flatpak build only

For lfdevs/mesa-for-android-container 406c855703729224ee9eb2cbe9334f687167f99d, and the turnip series. Order and checksums: [turnip-flatpak.series.json](turnip-flatpak.series.json).
The faults, and the project's rule on AI-written code: [project page](../projects/mesa.md).

| Patch | What it does | Kind | Licence |
|---|---|---|---|
| [turnip-dri-devices](3-xp-specific/mesa/turnip-dri-devices.patch) | turnip: also look for KGSL and the dma-heap under /dev/dri | xp-specific | MIT |

## Linux Kernel Library

For lkl/linux d0f76a77e8c2ca68bd7d96190b8da09040eab072. Order and checksums: [lkl.series.json](lkl.series.json).
The faults, and the project's rule on AI-written code: [project page](../projects/lkl.md).

| Patch | What it does | Kind | Licence |
|---|---|---|---|
| [virtio-flush](1-upstreamable/lkl/virtio-flush.patch) | lkl: virtio_blk: offer FLUSH and handle the flush request | upstreamable | GPL-2.0-only WITH Linux-syscall-note |
| [root-syncfs](3-xp-specific/lkl/root-syncfs.patch) | lklfuse: make an fsync of the root directory sync the whole file system | xp-specific | GPL-2.0-only |
| [lkl-idle](1-upstreamable/lkl/lkl-idle.patch) | lkl: park the idle task when nothing runs | upstreamable | GPL-2.0-only WITH Linux-syscall-note |
| [blk-mq-idle](1-upstreamable/lkl/blk-mq-idle.patch) | blk-mq: stop the timeout timer of an idle queue on LKL | upstreamable | GPL-2.0-only |
| [mount-ready](1-upstreamable/lkl/mount-ready.patch) | lklfuse: open the inner file system before the FUSE mount appears | upstreamable | GPL-2.0-only |
| [readonly-disk](1-upstreamable/lkl/readonly-disk.patch) | lkl: virtio_blk: let a disk be read-only | upstreamable | GPL-2.0-only AND GPL-2.0-only WITH Linux-syscall-note |
| [ro-fallback](4-downstream-only/lkl/ro-fallback.patch) | lklfuse: don't write to an NTFS volume with a hibernated Windows on it | downstream-only | GPL-2.0-only |
| [caller-credentials](3-xp-specific/lkl/caller-credentials.patch) | lklfuse: run each request with the credentials of its caller | xp-specific | GPL-2.0-only |
| [lkl-hot-put](1-upstreamable/lkl/lkl-hot-put.patch) | lkl: keep the host task current for a moment after a host call | upstreamable | GPL-2.0-only AND GPL-2.0-only WITH Linux-syscall-note |
| [lklfuse-malloc-arena](1-upstreamable/lkl/lklfuse-malloc-arena.patch) | lklfuse: use a single malloc arena | upstreamable | GPL-2.0-only |
| [lklfuse-memory](4-downstream-only/lkl/lklfuse-memory.patch) | lklfuse: give LKL 32 MiB of memory by default instead of 64 | downstream-only | GPL-2.0-only |
| [lklfuse-writeback](1-upstreamable/lkl/lklfuse-writeback.patch) | mm: write dirty data back sooner on LKL | upstreamable | GPL-2.0-only |
| [lklfuse-jbd2](1-upstreamable/lkl/lklfuse-jbd2.patch) | jbd2: limit a transaction to an eighth of memory on LKL | upstreamable | GPL-2.0-or-later |
| [f2fs-host-tables](1-upstreamable/lkl/f2fs-host-tables.patch) | f2fs: take the tables that grow with the volume from host memory on LKL | upstreamable | GPL-2.0-only |
| [f2fs-dirty-threshold](1-upstreamable/lkl/f2fs-dirty-threshold.patch) | f2fs: start a checkpoint earlier on LKL | upstreamable | GPL-2.0-only |
| [xfs-cil-limit](1-upstreamable/lkl/xfs-cil-limit.patch) | xfs: limit the log items in memory on LKL | upstreamable | GPL-2.0-only |
| [xfs-log-force-reclaim](1-upstreamable/lkl/xfs-log-force-reclaim.patch) | xfs: write the log when reclaim finds pinned inodes on LKL | upstreamable | GPL-2.0-only |
| [xfs-buf-reserve](4-downstream-only/lkl/xfs-buf-reserve.patch) | xfs: keep a reserve of larger blocks for buffers on LKL | downstream-only | GPL-2.0-only |
| [xfs-vmalloc-mayfail](1-upstreamable/lkl/xfs-vmalloc-mayfail.patch) | xfs: let allocations fail instead of ending LKL | upstreamable | GPL-2.0-only |
| [xfs-recovery-memory](4-downstream-only/lkl/xfs-recovery-memory.patch) | xfs: fail the mount if log recovery needs too much memory on LKL | downstream-only | GPL-2.0-only |
| [lklfuse-enomem-exit](1-upstreamable/lkl/lklfuse-enomem-exit.patch) | lklfuse: let LKL end the process when a mount runs out of memory | upstreamable | GPL-2.0-only AND GPL-2.0-only WITH Linux-syscall-note |
| [btrfs-replay-giveup](1-upstreamable/lkl/btrfs-replay-giveup.patch) | btrfs: end LKL when log replay runs out of memory | upstreamable | GPL-2.0-only |
| [lkl-vmalloc-mayfail](1-upstreamable/lkl/lkl-vmalloc-mayfail.patch) | fs: let large buffers for extended attributes fail on LKL | upstreamable | GPL-2.0-only |
| [ntfs3-valid-size](1-upstreamable/lkl/ntfs3-valid-size.patch) | fs/ntfs3: store the valid size whenever it has changed | upstreamable | GPL-2.0-only |
| [ntfs3-write-end-valid](4-downstream-only/lkl/ntfs3-write-end-valid.patch) | fs/ntfs3: raise the valid size in ntfs_write_end() | downstream-only | GPL-2.0-only |
| [ntfs3-read-across-valid](4-downstream-only/lkl/ntfs3-read-across-valid.patch) | fs/ntfs3: don't read a block over newer data in the page | downstream-only | GPL-2.0-only |
| [ntfs3-compress-nommu](1-upstreamable/lkl/ntfs3-compress-nommu.patch) | fs/ntfs3: read and write compressed files without an MMU | upstreamable | GPL-2.0-only |
| [ntfs3-compress-write-dirty](1-upstreamable/lkl/ntfs3-compress-write-dirty.patch) | fs/ntfs3: mark the inode dirty after a compressed write | upstreamable | GPL-2.0-only |
| [ntfs3-allocate-zeroout](1-upstreamable/lkl/ntfs3-allocate-zeroout.patch) | fs/ntfs3: free the clusters whose zeroing failed | upstreamable | GPL-2.0-only |
| [ntfs3-fsync-wait-lock](1-upstreamable/lkl/ntfs3-fsync-wait-lock.patch) | fs/ntfs3: let fsync wait for a busy inode | upstreamable | GPL-2.0-only |
| [ntfs3-compress-write-4g](2-backports/lkl/ntfs3-compress-write-4g.patch) | fs/ntfs3: write compressed files past 4 GiB in the right place | backport | GPL-2.0-only |
| [ntfs3-compress-write-error](1-upstreamable/lkl/ntfs3-compress-write-error.patch) | fs/ntfs3: tell what a failed compressed write has stored | upstreamable | GPL-2.0-only |
| [ntfs3-compress-host-memory](1-upstreamable/lkl/ntfs3-compress-host-memory.patch) | fs/ntfs3: take the compression buffers from host memory on LKL | upstreamable | GPL-2.0-only |
| [lklfuse-short-write](1-upstreamable/lkl/lklfuse-short-write.patch) | lklfuse: report how much was stored when a write fails half way | upstreamable | GPL-2.0-only |
| [lklfuse-hidden-unlink](1-upstreamable/lkl/lklfuse-hidden-unlink.patch) | lklfuse: remove .fuse_hidden files, and sync before a stop | upstreamable | GPL-2.0-only |
| [ntfs3-attr-frame-alloc](1-upstreamable/lkl/ntfs3-attr-frame-alloc.patch) | fs/ntfs3: allocate a unit of a sparse file completely | upstreamable | GPL-2.0-only |
| [ntfs3-attr-frame-partial](1-upstreamable/lkl/ntfs3-attr-frame-partial.patch) | fs/ntfs3: keep the data of a partly allocated unit in a sparse file | upstreamable | GPL-2.0-only |
| [ntfs3-punch-small](1-upstreamable/lkl/ntfs3-punch-small.patch) | fs/ntfs3: zero small holes too | upstreamable | GPL-2.0-only |
| [ntfs3-set-size-flags](1-upstreamable/lkl/ntfs3-set-size-flags.patch) | fs/ntfs3: read the attribute's flags before the record changes | upstreamable | GPL-2.0-only |
| [ntfs3-host-run-tables](1-upstreamable/lkl/ntfs3-host-run-tables.patch) | fs/ntfs3: take large run lists from host memory on LKL | upstreamable | GPL-2.0-only |
| [lklfuse-mem-retry](4-downstream-only/lkl/lklfuse-mem-retry.patch) | lklfuse: try a mount again with 128 MiB when memory runs out | downstream-only | GPL-2.0-only |
| [ntfs3-errors-told](1-upstreamable/lkl/ntfs3-errors-told.patch) | fs/ntfs3: report errors when a directory is read | upstreamable | GPL-2.0-only |
| [ntfs3-truncate-error](1-upstreamable/lkl/ntfs3-truncate-error.patch) | fs/ntfs3: report the error of a failed truncate | upstreamable | GPL-2.0-only |
| [ntfs3-index-error](1-upstreamable/lkl/ntfs3-index-error.patch) | fs/ntfs3: don't lose names when a directory can't grow | upstreamable | GPL-2.0-only |
| [fat-release-no-sleep](4-downstream-only/lkl/fat-release-no-sleep.patch) | fat: don't sleep when a file is closed with the 'flush' option | downstream-only | GPL-2.0-only |
| [btrfs-dirty-metadata-limit](1-upstreamable/lkl/btrfs-dirty-metadata-limit.patch) | btrfs: write dirty metadata back earlier on LKL | upstreamable | GPL-2.0-only |
| [ntfs3-truncate-keeps-data](1-upstreamable/lkl/ntfs3-truncate-keeps-data.patch) | fs/ntfs3: keep the data of a file when shortening it fails | upstreamable | GPL-2.0-only |
| [ntfs3-run-warn-host](1-upstreamable/lkl/ntfs3-run-warn-host.patch) | fs/ntfs3: don't warn about large run lists on LKL | upstreamable | GPL-2.0-only |
| [ntfs3-attr-list-host](1-upstreamable/lkl/ntfs3-attr-list-host.patch) | fs/ntfs3: take large attribute lists from host memory on LKL | upstreamable | GPL-2.0-only |
| [ntfs3-compress-store-used](1-upstreamable/lkl/ntfs3-compress-store-used.patch) | fs/ntfs3: copy only the used part of a compressed frame | upstreamable | GPL-2.0-only |
| [lklfuse-readdir-rewind](1-upstreamable/lkl/lklfuse-readdir-rewind.patch) | lklfuse: start over when a directory is read from offset 0 | upstreamable | GPL-2.0-only |
| [lklfuse-open-excl](1-upstreamable/lkl/lklfuse-open-excl.patch) | lklfuse: pass O_EXCL on when a file is created | upstreamable | GPL-2.0-only |
| [lklfuse-fileid](3-xp-specific/lkl/lklfuse-fileid.patch) | lklfuse: tell the client which names belong to the same file | xp-specific | GPL-2.0-only |
| [exfat-zero-new-buffers](2-backports/lkl/exfat-zero-new-buffers.patch) | exfat: fix the new buffer was not zeroed before writing | backport | GPL-2.0-or-later |
| [udf-inline-expand](2-backports/lkl/udf-inline-expand.patch) | udf: fix data loss when a small file grows out of its inode | backport | GPL-2.0-only |
| [ntfs3-compress-write-zero](2-backports/lkl/ntfs3-compress-write-zero.patch) | fs/ntfs3: zero new pages before a compressed write | backport | GPL-2.0-only |
| [ntfs3-compress-write-undo](1-upstreamable/lkl/ntfs3-compress-write-undo.patch) | fs/ntfs3: undo a compressed write that runs out of space | upstreamable | GPL-2.0-only |
| [ntfs3-run-unpack-sparse](1-upstreamable/lkl/ntfs3-run-unpack-sparse.patch) | fs/ntfs3: keep a hole when a run is loaded from its middle | upstreamable | GPL-2.0-only |
| [ntfs3-attr-frame-undo](1-upstreamable/lkl/ntfs3-attr-frame-undo.patch) | fs/ntfs3: repack only the changed segment when undoing an allocation | upstreamable | GPL-2.0-only |
| [ntfs3-fallocate-grown](1-upstreamable/lkl/ntfs3-fallocate-grown.patch) | fs/ntfs3: set the size back when fallocate fails | upstreamable | GPL-2.0-only |
| [ntfs3-allocate-undo-length](1-upstreamable/lkl/ntfs3-allocate-undo-length.patch) | fs/ntfs3: free only the clusters that were found | upstreamable | GPL-2.0-only |
| [ntfs3-zero-segment](2-backports/lkl/ntfs3-zero-segment.patch) | fs/ntfs3: don't zero past the end of a page | backport | GPL-2.0-only |
| [ntfs3-compress-read-valid](1-upstreamable/lkl/ntfs3-compress-read-valid.patch) | fs/ntfs3: read zeros past the valid size of a stored frame | upstreamable | GPL-2.0-only |
| [ntfs3-attr-frame-segment](1-upstreamable/lkl/ntfs3-attr-frame-segment.patch) | fs/ntfs3: repack the right part of a sparse file's mapping | upstreamable | GPL-2.0-only |
| [ntfs3-run-unpack-bounds](2-backports/lkl/ntfs3-run-unpack-bounds.patch) | fs/ntfs3: reject a run that wraps past the end of the volume | backport | GPL-2.0-only |
| [udf-extend-empty-indirect](1-upstreamable/lkl/udf-extend-empty-indirect.patch) | udf: find the last extent before an empty indirect one | upstreamable | GPL-2.0-only |
| [exfat-unaligned-direct-write](2-backports/lkl/exfat-unaligned-direct-write.patch) | exfat: fix file being changed by unaligned direct write | backport | GPL-2.0-or-later |
| [lkl-nommu-gup-pin](2-backports/lkl/lkl-nommu-gup-pin.patch) | mm: count pins as pins, and know the zero page, without an MMU | backport | GPL-2.0-only |
| [lkl-nommu-fault-in](1-upstreamable/lkl/lkl-nommu-fault-in.patch) | mm/gup: don't call fixup_user_fault() without an MMU | upstreamable | GPL-2.0-only |
| [lklfuse-odirect](1-upstreamable/lkl/lklfuse-odirect.patch) | lklfuse: make O_DIRECT work | upstreamable | GPL-2.0-only |
