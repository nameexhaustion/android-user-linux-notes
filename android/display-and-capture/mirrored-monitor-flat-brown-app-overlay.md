---
devices: [SM-S731B, TB522FU]
component: App overlays on a display that mirrors another one
status: workaround-tested
---

# A mirrored monitor shows one flat dark brown when an app puts a night-light or dimming overlay on it

📱 Samsung SM-S731B · Android 17 (One UI) · Xclipse 940<br>
▤ Lenovo TB522FU · Android 17 (ZUXOS) · Adreno 830

- **Symptom:** a monitor that mirrors the phone or tablet shows nothing but one dark colour. The built-in
  screen is fine.
- **Cause:** an app has added its own overlay window to the monitor. While the monitor mirrors, Android shows
  only the overlay's colour, not the mirrored picture. Why was not traced.
- **Fix:** in the app that draws the overlay: never add one to a mirroring display.
  - **Workarounds for users:** turn off the app that tints or dims the screen, or switch the monitor from mirroring to DeX
    or Extend.

![A monitor that mirrors another screen. With an overlay of its own it is one flat dark brown. When only the built-in screen is tinted, the monitor shows the mirrored desktop in warm colours.](assets/mirror-overlay-brown.svg)

*Drawn from measured values: the brown is the recorded colour, and the ratio of blue to red on the right is the
recorded one. The desktop and the green level are invented.*

## What to do

**In an app that tints or dims screens,** put the overlay on the built-in screen only while a monitor
mirrors it. The mirror already carries the tint.

An app has no public way to ask whether a display mirrors. The field that says so, `canHostTasks`, is hidden,
and Android refused it to an app. The secure setting `mirror_built_in_display` was 1 while mirroring and 0
otherwise on both devices. It can't be trusted everywhere:

- On the SM-S731B it is also 1 with no monitor connected.
- On Honor's MagicOS it can be 1 in every mode. Read `external_display_mode` there: 1 means Extend, and
  0 and 2 mean that the monitor mirrors.

**A helper that runs from `adb shell`** may read the hidden field. `DisplayManagerGlobal.getDisplayInfo` with
`type` 2 (external) and `canHostTasks` false means that the monitor mirrors. This was right in every mode on
the SM-S731B, the TB522FU and a ▤ Honor YLE-W09. On the two tablets the display's number stays the same when the mode changes. The
Samsung phone removes the monitor and adds it again under a new number. In both cases,
[listen for the change](display-listener-misses-changes-android-17.md).

## How to check

Close the app that draws the overlay. If the picture comes back, this is the fault. To read the
monitor's colour, run `adb shell screencap -d <id>`, with the id from
`adb shell dumpsys SurfaceFlinger --display-id`.

## Details

| Monitor | SM-S731B | TB522FU |
|---|---|---|
| Mirroring, with an overlay | (60, 25, 0) everywhere | (64, 27, 0) everywhere |
| Mirroring, built-in screen tinted only | Mirrored picture, tinted like the built-in screen | Mirrored picture, tinted like the built-in screen |
| DeX or Extend, with an overlay | Tinted correctly | Tinted correctly |

On the SM-S731B the overlay's opacity was 0.235, and 60 is 0.235 of 255. So the colour is what a warm overlay
gives over black. Turning Samsung's Eye comfort shield on or off changed nothing, and every colour transform
in SurfaceFlinger was neutral.

## Tested on

- The night-light overlay of xp, with 1920 × 1080 monitors, on 30 November 2026.
- On the SM-S731B the fault was seen on the monitor itself. On the TB522FU it was seen only in a capture
  of the monitor.
- Overlays of other apps, and wireless mirroring, weren't tried.

**Also searched as:** night light overlay · blue light filter · screen dimmer · `TYPE_APPLICATION_OVERLAY` · Screen mirroring · brown screen
