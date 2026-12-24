---
component: Mesa Turnip, low-resolution depth testing
status: workaround-tested
---

# White rectangles cover the sidebar in Firefox's settings on Turnip

Qualcomm Adreno with Mesa Turnip · device model not recorded

- **Symptom:** white boxes hide parts of the sidebar on Firefox's settings page.
- **Cause:** unknown. The boxes go away without Turnip's low-resolution depth test, a shortcut for skipping
  hidden pixels.
- **Fix:** none known.
  - **Workarounds for users:** start Firefox with `TU_DEBUG=nolrz`.

![Two Firefox settings pages. On the left, white boxes hide entries of the sidebar. On the right every entry can be read.](assets/turnip-firefox-settings.svg)

*Illustration. The number and place of the boxes are invented.*

## What to do

Quit Firefox completely, then run:

```sh
TU_DEBUG=nolrz firefox
```

Set it for Firefox only, since it turns off an optimization. Try a newer Mesa too: Turnip received many fixes in
this area up to September 2026
([the last one noted](https://gitlab.freedesktop.org/mesa/mesa/-/merge_requests/44200)). Whether they cure these
boxes was not tested.

## How to check

Open the same settings page with and without the variable. On Qualcomm's own driver, tiles that flash or show old
content are [a different fault](firefox-stale-tiles-zink-norp.md).

## Tested on

- One comparison in Firefox for Linux, before 7 October 2026. The device and the Turnip version were not recorded.

**Also searched as:** LRZ · `about:preferences` · white patches · KGSL
