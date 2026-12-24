---
devices: [TB710FU]
component: Wayland compositors that offer color management (wp_color_manager_v1)
status: workaround-tested
---

# Chrome on Wayland keeps the screen in HDR mode, or uses twice the GPU time, for ordinary pages

▤ Lenovo TB710FU · Android 16 · Snapdragon 8 Gen 3 · Adreno 750 · HDR screen, 750 cd/m²

- **Symptom:** after a compositor adds color management, an ordinary web page in Chrome keeps the screen in HDR mode. Or
  the GPU works about twice as hard as before.
- **Cause:** Chrome draws the whole window in the format that the compositor's color description suggests, ordinary
  pages included.
- **Fix:** in the compositor: prefer plain SDR for each window, and switch to the HDR description only while HDR content
  plays.
  - **Workarounds for users:** start Chrome with `--disable-features=WaylandWpColorManagerV1`. HDR video then loses its
    brightness.

## What to do

Two descriptions matter, the output's and the one *preferred* for a surface. What Chrome did with each:

| The compositor describes | Chrome draws | Result |
|---|---|---|
| BT.2020 with PQ | Every window in PQ | The screen stays in HDR mode |
| SDR with headroom: gamma 2.2, reference white 203, peak 750 cd/m² | Every window in 16-bit float (FP16) | GPU 12–13% busy |
| Plain SDR as the *preferred* one, SDR with headroom for the output | 8 bits a channel | GPU 6.8–7.0% busy |

1. Describe the **output** as SDR with headroom. Pages then still see an HDR screen, and YouTube still sends HDR.
2. Give each **surface** plain SDR as its preferred description.
3. When HDR content starts, send `preferred_changed` with the output's description. Chrome switched to FP16 in about 0.1
   s.
4. Switch back about a second after it ends, not at once: Chrome replaces a video's decoder as it starts. Don't switch
   while a video is only paused.

xp knows that HDR plays because it also provides the video decoder. A compositor without that needs another sign, such
as a surface with its own PQ or HLG description.

If the whole window becomes brighter with HDR video, see
[that page](../../android/display-and-capture/hdr-video-brightens-whole-window.md).

## Tested on

- Chrome for Linux in xp's compositor, 2 October 2026, playing a 720p 60 fps video in a maximized window. CPU use didn't
  change.
- In Chromium's source on 23 December 2026, headroom (the target's peak divided by the reference white) still makes the
  whole window use the HDR format. Newer versions weren't measured.

## References

- Chromium:
  [`wayland_wp_image_description.cc`](https://github.com/chromium/chromium/blob/main/ui/ozone/platform/wayland/host/wayland_wp_image_description.cc)
- Wayland: [color management protocol](https://wayland.app/protocols/color-management-v1)

**Also searched as:** `wp_color_management_surface_feedback_v1` · `get_preferred` · RGBA16161616F · BT.2020 PQ · HDR headroom
