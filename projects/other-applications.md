[Field guide](../README.md) / [Projects](README.md)

# LibreOffice, Parsec and Minecraft: known faults

Programs with one or two recorded faults. xp carries no patch for it.

## LibreOffice

| Symptom | Devices | Fix |
|---|---|---|
| [LibreOffice with GTK4 crashes the first time it starts](../linux/apps/libreoffice-gtk4-crashes-on-first-start.md) | PKM110, TB710FU | In LibreOffice: fix the dialog converter (not tried). **Workarounds for users:** start it again, or use the GTK3 interface |
| [LibreOffice's "Document in Use" dialog is hidden behind an empty start window](../linux/x11-and-wayland/libreoffice-document-in-use-dialog-hidden.md) | PKM110 | In the compositor: move the dialog onto the window that appears after it |

## Parsec

| Symptom | Devices | Fix |
|---|---|---|
| [Parsec disconnects at once with `decode_frame[341] = -17`](../linux/apps/parsec-no-video-decoder-with-ffmpeg-8.md) | Not device-specific | In Parsec: stop requiring `avcodec_close` (not tried). **Workarounds for users:** add a substitute library (not confirmed) |
| [Parsec's menus ignore a tap from an on-screen trackpad](../android/windows-and-input/zero-length-click-is-missed.md) | YLE-W09 | In the trackpad app: hold the button for 60 ms. **Workarounds for users:** use a physical mouse |

## Minecraft

| Symptom | Devices | Fix |
|---|---|---|
| [Minecraft sometimes crashes seconds after starting](../graphics/mesa/zink-random-crash-threaded-context.md) | TB710FU | In Mesa: allocate the render pass list at full size. **Workarounds for users:** switch Minecraft to its own Vulkan renderer |
| [A program crashes at exit after it used a custom Vulkan driver](../linux/system/program-crashes-at-exit-after-vulkan-driver-unloaded.md) | Not recorded | In the driver: link with `-z nodelete` |
