---
devices: [TB522FU, TB710FU]
component: Wayland compositors that release Chromium's buffers only after the display's fence
status: workaround-tested
---

# Chrome and Electron drop up to half their frames on Wayland when the compositor releases buffers late

▤ Lenovo TB710FU · Android 16 · Snapdragon 8 Gen 3 · 120 Hz<br>
▤ Lenovo TB522FU · Android 16 (ZUXOS 2.0) · Snapdragon 8 Elite · 120 Hz

- **Symptom:** scrolling in Chrome for Linux or an Electron app is uneven at a high refresh rate. Many frames
  stay on screen for two refreshes, although neither the CPU nor the GPU is busy.
- **Cause:** Chrome reports a frame as finished only when every buffer of the frame before it has been released.
  If the compositor waits until the display has let go of the buffer, that takes one more refresh, and Chrome
  holds back its next frame.
- **Fix:** in the compositor: put the display's release fence into the client's dma-buf, then send
  `wl_buffer.release` at once. Only do this for Chromium clients. It needs Linux 6.0.

## What to do

1. When the display system says that it will let go of a buffer, take the release fence that comes with it. On
   Android that is SurfaceFlinger's completion callback.
2. If the fence hasn't signalled, import it into the client's dma-buf with `DMA_BUF_IOCTL_IMPORT_SYNC_FILE` and
   `DMA_BUF_SYNC_READ`.
3. Send `wl_buffer.release` immediately. At every release, Chrome exports the fences of the dma-buf and makes
   its GPU wait for them before it draws.
4. If the import fails, as it does before Linux 6.0, wait for the fence as before and release the buffer then.

**Don't do this for every client.** Zink doesn't read a dma-buf's fences before it draws, so it would draw into
a buffer that is still on the screen.

**Recognise Chromium by its files, not its name.** Electron apps run under names of their own. Look in
`/proc/<pid>/maps` for `chrome_100_percent.pak` or `chrome_200_percent.pak`. Chrome, Electron and CEF map one of
them before they connect.

## How to check

Start the same Electron program twice, the second time through a symbolic link named `chrome`. If your
compositor decides by name, only the second one scrolls evenly.

In a Chrome trace, compare `BACKEND_SEND_BUFFER_POST_SUBMIT` with `BACKEND_FINISH_BUFFER_SWAP`. The gap is the
time from the commit to its acknowledgement.

## Details

On the TB710FU, with scripted flings in Chrome for Linux:

| | Released after the fence | Released at the callback |
|---|---|---|
| Dropped frames | 44–49% | 2.3% |
| Delayed scroll frames | 39–60% | 11–12% |
| Commit to acknowledgement, median | 13.9 ms | 6.4 ms |

Chrome on Android had 3.3% delayed scroll frames there. [Presentation times and
deadlines](chrome-frames-one-refresh-late-presentation-times.md) explain most of the remaining gap.

On the TB522FU, with a page that scrolls on every frame, the share of late frames was:

| Program | Before | After the check by file |
|---|---|---|
| Electron 43, own name | 38–39% | 0.3–0.7% |
| Chrome 158, renamed | 40% | 1.1–1.5% |
| Chrome 158, named `chrome`, already released early before | 10–11% | 1.3–1.4% |

The last row got better too, so part of the difference comes from a tablet that was less busy.

## Tested on

- xp's compositor, in October and November 2026. The clients used the fences inside the dma-buf, not
  `wp_linux_drm_syncobj_v1`. With that protocol the compositor passes the release fence explicitly. It wasn't
  tested.
- Slower screens hide the fault. On a Honor YLE-W09, Electron scrolled evenly at 90 Hz without the fix, and at
  60 Hz the fix made no difference.
- A screenshot during a scroll showed no tearing or stale tiles. Flings weren't checked for that by eye.
- Not checked against current Chromium source.

**Also searched as:** swap throttled · Viz · janky scrolling · implicit sync
