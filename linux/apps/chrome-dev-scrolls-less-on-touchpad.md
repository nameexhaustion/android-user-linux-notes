---
devices: [TB522FU]
component: Chrome Dev 160 on Wayland, WaylandUnscaledTouchpadScrolling
status: workaround-tested
---

# Chrome Dev scrolls too little on a touchpad and misses the swipe back on Wayland

▤ Lenovo TB522FU · Android 17 (ZUXOS 2.5)

- **Symptom:** the same touchpad swipe scrolls less in Chrome Dev than in Chrome Stable, and a sideways swipe doesn't
  go back.
- **Cause:** probably a Chromium experiment, `WaylandUnscaledTouchpadScrolling`, that multiplies touchpad movement
  by a much smaller number.
- **Fix:** none known.
  - **Workarounds for users:** start Chrome with `--disable-features=WaylandUnscaledTouchpadScrolling`.

## What to do

Quit Chrome completely, then run:

```sh
google-chrome-unstable --disable-features=WaylandUnscaledTouchpadScrolling
```

## How to check

Open `chrome://version/?show-variations-cmd` and search for the feature's name. Chrome assigns experiments at random, so
another copy of the same version may behave differently.

## Details

Chromium normally [multiplies touchpad movement by 12](https://chromium.googlesource.com/chromium/src/+/refs/tags/160.0.8171.0/ui/ozone/platform/wayland/host/wayland_pointer.cc).
The experiment uses [2.5 by default](https://chromium.googlesource.com/chromium/src/+/refs/tags/160.0.8171.0/ui/ozone/common/features.cc)
in the [same scroll path](https://chromium.googlesource.com/chromium/src/+/refs/tags/160.0.8171.0/ui/ozone/platform/wayland/host/wayland_event_source.cc).
By that, a swipe back would need about 4.8 times the movement. This is calculated from the source, not measured.

Saved experiment settings gave the smaller factors to 75% of Dev copies and 3% of Stable copies.

## Tested on

- Chrome Dev 160.0.8171.0 against Chrome Stable 158 and Firefox Developer Edition 162, in the same Linux system. With
  the option, both scrolling and the swipe were seen to work again on the tablet.
- Whether the experiment was active in that copy of Chrome was not read.

## References

- Chromium: [commit 656330fb](https://chromium.googlesource.com/chromium/src/+/656330fb3e0fe2674fbda89be09221745cf9afbb),
  September 2026, adds a new touchpad factor on Wayland and says a field trial will use 2, 2.5 and 3.

**Also searched as:** history navigation · overscroll · touchpad too slow
