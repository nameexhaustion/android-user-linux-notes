---
devices: [TB710FU]
component: Firefox for Linux on Wayland, HDR video
status: workaround-tested
---

# HDR video looks like SDR in Firefox for Linux

▤ Lenovo TB710FU · Android 16 · Snapdragon 8 Gen 3 · HDR screen

- **Symptom:** an HDR video plays in Firefox on an HDR screen, but without the extra brightness. Chrome shows it in HDR.
- **Cause:** HDR is off by default in Firefox for Linux. Firefox converts the video to SDR in its own window.
- **Fix:** none needed in the page or driver. It is a setting.
  - **Workarounds for users:** in `about:config`, set `gfx.color_management.hdr` to `true` and restart Firefox (not
    tested under this name). In Firefox 150 and older it is `gfx.wayland.hdr`.

## What to do

If HDR stays off, open `about:support` and look for the HDR entry among the graphics features. Firefox needs from the
desktop:

- the Wayland protocol for color management, with parametric descriptions, BT.2020 and PQ
- the protocol for fractional scaling, and `wp_viewporter`

`gfx.webrender.compositor.force-enabled` forces the part of Firefox that hands video to the desktop. That is what our
test relied on. Try it if the first setting isn't enough.

Both settings are experimental. Reports about
[drawing errors with HDR on](https://bugzilla.mozilla.org/buglist.cgi?quicksearch=ALL%20gfx.wayland.hdr) are in
Mozilla's bug tracker, some of them still open.

## Details

| Checked on 23 December 2026, in Firefox's source | Default on Linux |
|---|---|
| 150 and older | Off, `gfx.wayland.hdr` |
| 151 to 162, and beta 163 | Off, `gfx.color_management.hdr` |
| Nightly 164 | On |

With the forced setting, Firefox 157 didn't call the page's `requestVideoFrameCallback` for such video. It counted 0
frames while the video played.

## Tested on

- Firefox 157 in xp, 1 and 5 October 2026, with `gfx.wayland.hdr` and `gfx.webrender.compositor.force-enabled` set. HEVC
  and VP9 video became an HDR layer (BT.2020 PQ) that the screen's hardware showed directly. With the defaults it was
  converted to SDR.
- Firefox 157 no longer reads `gfx.wayland.hdr`, so the second setting probably did it alone. That wasn't tested
  separately.
- Nobody compared the screen by eye: the result was read from Android's list of layers.

## References

- Firefox:
  [`StaticPrefList.yaml`](https://github.com/mozilla-firefox/firefox/blob/main/modules/libpref/init/StaticPrefList.yaml),
  [`GfxInfo.cpp`](https://github.com/mozilla-firefox/firefox/blob/main/widget/gtk/GfxInfo.cpp)

**Also searched as:** HDR10 · tone mapping · `wp_color_manager_v1` · video-dynamic-range
