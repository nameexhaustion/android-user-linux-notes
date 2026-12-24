---
devices: [TB710FU]
component: Display hardware path for extended-range layers without HDR content
status: workaround-tested
---

# An ordinary page gets darker and flashes when menus open in an HDR-capable app on the Lenovo TB710FU

▤ Lenovo TB710FU · Android 16 · Snapdragon 8 Gen 3 · Adreno 750

- **Symptom:** an app window that could show HDR, but shows only normal content, looks dimmed. Its brightness flashes
  as menus and other popups open and close.
- **Cause:** the window's layer has an extended-range data space. The display hardware dims such a layer, even
  when the app asks for no extra brightness. Why it does so is unknown.
- **Fix:** in the app: use a full-range data space, and switch to extended range only while HDR is playing.

![Eight numbered frames of a web page. With extended range all the time, the page is darker in frames 2 and 4, when a menu is open. With full range until HDR plays, all four frames are equally bright.](assets/hdr-capable-window-dims.svg)

*Illustration. The page, the amount of dimming and the order of the frames are invented. The dimming wasn't measured,
and whether the page was dark with the menu open or closed wasn't recorded.*

## What to do

For app developers who set data spaces on their own layers:

1. While the content is ordinary, give the layer the same data space in **full range**. In Java, `DataSpace.pack` builds it
   from the same standard and transfer with `RANGE_FULL`.
2. When HDR starts, set the extended-range data space and ask for extra brightness with
   `setExtendedRangeBrightness`.
3. When HDR stops, go back to full range, even if the app has no new frame to show.

Asking for a desired ratio of 1.0 isn't enough. The layer stays an extended-range one.

## How to check

Show a white page in the affected window, then open and close a menu while you watch the page. In
`adb shell dumpsys SurfaceFlinger`, find the layer's data space and whether the display hardware (`DEVICE`) or the
GPU (`CLIENT`) shows it.

## Details

Android can move a layer between the display hardware and the GPU when the set of layers changes, as it does when a
menu opens. That would explain the flashes, but no record of it was kept.

At that time, the app also told Android too high a current ratio, which
[brightened its whole window during HDR](../../android/display-and-capture/hdr-video-brightens-whole-window.md). Whether
the dimming appears with a correct ratio wasn't tested on its own.

While HDR does play, the same tablet can show
[a grey screen in full screen at 60 Hz](lenovo-tb710fu-fullscreen-hdr-video-grey.md). Changing the range isn't a good fix
for that one, because the picture then gets too bright.

## Tested on

- Chrome for Linux in xp, which shows Linux windows as Android layers, on 1 October 2026. The fault
  was seen on the tablet and not measured.
- Native Android apps with HDR weren't compared, and no other device was checked for it.

**Also searched as:** `RANGE_EXTENDED` · scRGB · setBufferDataSpace · flicker · popup · dimmed window
