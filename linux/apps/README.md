[Field guide](../../README.md) / [Linux](../README.md)

# Linux apps: Chrome, Electron, LibreOffice and others

Faults of single programs, or of the way they use video, cameras and windows.

| Symptom | Devices | Fix |
|---|---|---|
| [A Discord stream shows frames out of order](discord-live-stream-frames-out-of-order.md) | TB710FU, TB336FU | In the VA-API driver: wait for the frame when it is drawn. **Workarounds for users:** turn off hardware decoding (not tested) |
| [Two streams freeze in Discord or play at a low frame rate in Chrome](two-videos-freeze-chromium-vaapi-lock.md) | TB710FU, CPH2343 | Use the VA-API driver's own name and wait when drawing each frame, outside the lock. The two changes helped in Chrome and weren’t rechecked in Discord |
| [Chrome uses about 630 MB more graphics memory for a 4K video](chrome-4k-video-graphics-memory.md) | PKM110 | None known. **Workarounds for users:** start Chrome with `--disable-accelerated-video-decode`, at the cost of CPU time |
| [LibreOffice with GTK4 crashes the first time it starts](libreoffice-gtk4-crashes-on-first-start.md) | PKM110, TB710FU | In LibreOffice: fix the dialog converter (not tried). **Workarounds for users:** start it again, or use the GTK3 interface |
| [Chrome never loads a page with a new profile](chrome-stuck-loading-hidden-keyring-dialog.md) | PKM110 | In the window manager: keep the keyring's prompt on top. **Workarounds for users:** find the hidden dialog and answer or cancel it |
| [PostgreSQL fails with "could not create shared memory segment: Function not implemented"](postgresql-shmget-function-not-implemented.md) | CPH2343, PKM110 | In the layer that runs Linux programs: emulate System V shared memory. **Workarounds for users:** try `proot --sysvipc` (not tested) |
| [Discord's screen share button does nothing ("Unavailable cursor mode 2")](discord-share-button-does-nothing-cursor-mode.md) | TB710FU | In the desktop portal's backend: offer the embedded cursor mode |
| [An X11 Electron window stays shrunk after moving to a monitor](electron-x11-window-shrunk-after-monitor-change.md) | TB522FU | In the window manager: rescale the size limits. **Workarounds for users:** make the window wider |
| [Chrome Dev scrolls too little on a touchpad](chrome-dev-scrolls-less-on-touchpad.md) | TB522FU | None known. **Workarounds for users:** start Chrome with `--disable-features=WaylandUnscaledTouchpadScrolling` |
| [Obsidian from Flathub stays light when the system is dark](obsidian-flatpak-stays-light-adwaita-dark-missing.md) | TB522FU | In Chromium: changed in a later version (not tested). **Workarounds for users:** give Flatpak apps the `Adwaita-dark` theme |
| [Chrome opens the front camera instead of the rear one](chrome-opens-wrong-camera.md) | TB336FU | In the web page: request the exact camera ID. **Workarounds for users:** put the camera first in `chrome://settings/content/camera` |
| [A virtual webcam looks too dark in Chrome: dark areas turn black](chrome-webcam-dark-areas-black-full-range.md) | Not recorded | In the program that feeds the webcam: convert to limited range |
| [Chrome 156 follows each switch between light and dark one step late](chrome-156-light-dark-switch-one-step-late.md) | YLE-W09 | Not seen in Chrome 158. **Workarounds for users:** update, or restart Chrome after a switch |
| [Text has coloured fringes on a tablet or its monitor](coloured-fringes-around-text-rotating-screen.md) | TB710FU | In fontconfig: `rgba` none and slight hinting |
| [Text reads backwards in Chrome's camera preview](chrome-rear-camera-preview-mirrored.md) | Not device-specific | None known. Others see it the right way round |
| [Chrome's share picker offers only tabs](chrome-share-picker-shows-only-tabs.md) | Not device-specific | In the package or container: include the PipeWire client library and its configuration. **Workarounds for users:** install both, then restart Chrome |
| [AV1 video in Chrome jumps back and forth](chrome-video-jumps-back-and-forth-vaapi-av1.md) | TB710FU | In the VA-API driver: output hidden frames at once. **Workarounds for users:** turn off hardware decoding, or use Firefox |
| [Parsec disconnects at once with `decode_frame[341] = -17`](parsec-no-video-decoder-with-ffmpeg-8.md) | Not device-specific | In Parsec: stop requiring `avcodec_close` (not tried). **Workarounds for users:** add a substitute library (not confirmed) |
| [Programs started by an Electron app hold on to graphics memory](electron-child-processes-keep-window-buffers.md) | YLE-W09 | In Electron: mark the buffers close-on-exec (not tried). **Workarounds for users:** quit those programs |
| [`apt install firefox` installs no browser: "System doesn't have a working snapd"](ubuntu-firefox-no-working-snapd.md) | Not recorded | None needed in Firefox. **Workarounds for users:** install it from Mozilla's apt repository |
| ["Update available" in Claude Desktop seems to do nothing, or opens ChatGPT](claude-desktop-update-available-opens-another-app.md) | YLE-W09 | In the compositor: bring the X11 program forward. **Workarounds for users:** update with apt, and install a web browser (neither tried) |
| [Blender's Vulkan backend crashes when the swapchain has more than 5 images](blender-vulkan-crash-swapchain-images.md) | TB710FU | Fixed in Blender 5.4, in development. **Workarounds for users:** switch Blender to its OpenGL backend |
| [Firefox plays WebM but every MP4 fails with `NS_ERROR_DOM_MEDIA_METADATA_ERR`](firefox-mp4-metadata-error-libavcodec-missing.md) | Not recorded | In the system image: include `libavcodec`. **Workarounds for users:** install `libavcodec62` |
| [A Discord call has no call volume](discord-call-plays-as-media-no-role.md) | YLE-W09 | In the audio bridge: recognise Discord's stream names (not tried in a call). **Workarounds for users:** wear headphones against echo (not tested) |
| [Firefox for Linux doesn't use the hardware video encoder](firefox-no-hardware-video-encoding.md) | TB710FU, PKM110 | None known. **Workarounds for users:** use Chrome where the load of a call matters |
| [HDR video looks like SDR in Firefox for Linux](firefox-hdr-video-looks-sdr-pref.md) | TB710FU | None needed. **Workarounds for users:** set `gfx.color_management.hdr` to `true` (not tested under this name) |

Browsers that draw wrongly are usually a [graphics driver](../../graphics/README.md) fault. x86 and Windows programs are under
[FEX and Wine](../fex-and-wine/README.md).
