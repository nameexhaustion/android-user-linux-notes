---
devices: [TB710FU]
component: SurfaceFlinger colour matrix in screen capture
status: workaround-tested
---

# A screen share looks orange because Night Light is part of Android's screen capture

▤ Lenovo TB710FU · Android 16 · Snapdragon 8 Gen 3 · Adreno 750

- **Symptom:** while Night Light is on, people who watch your shared screen see a warm cast: white
  arrives as orange, and blue as dark teal.
- **Cause:** on this tablet, Night Light is a colour matrix that Android's compositor, SurfaceFlinger,
  applies to every screen it draws. The virtual display used for `MediaProjection` gets it too.
- **Fix:** in the capture app: measure the tint and apply its inverse.
  - **Workarounds for users:** turn Night Light off while you share.

![A shared page with the tint has an orange background, brown grey and a dark teal button. Corrected, it has a white background, neutral grey and a blue button.](assets/remote-tint.svg)

*Drawn from measured values on an invented page. The grey on the right is the input, since the corrected value wasn't recorded.*

## What to do

**If you develop a capture app:** measure the tint, because the settings don't predict it.

1. While you capture, keep a small private virtual display with patches of black, white, red, green and
   blue.
2. Read the patches back. They show the matrix that also applies to the capture.
3. Apply the inverse when you copy each frame. Skip it if the patches come back unchanged, or a device
   without this tint gets a cast of its own.

**If you share your screen:** turn off Night Light, and any setting that adapts the screen's colour to
the room's light. On the TB710FU, that second setting (`auto_color_temperature`) still tinted captures
with Night Light off. The Lenovo TB522FU has a similar adaptation. It never switches off completely, so captures there
are tinted most of the time.

## How to check

Share a white page and read its colour at the receiver, once with Night Light on and once with it off. If
white changes at the receiver, the tint is in the capture. If only the screen in front of you changes, the
display hardware adds it and the share is fine.

## Details

At 4020 K, captured white was (251, 202, 130), and grey 128 became (128, 101, 66). A button that was
(54, 116, 213) on the screen arrived as (40, 89, 108), and as (46, 111, 211) after correction. White came
back as (255, 255, 255) with Night Light on, off and during the fade.

The matrix scales each channel of the 8-bit values on its own. For 4020 K, Android's standard formula
gives 1, 0.85 and 0.61 for red, green and blue, but this tablet used 1, 0.787 and 0.515. With Night Light
off, the room-light setting left 1, 0.911 and 0.812.

**Limits of the correction.** A channel that was scaled down keeps fewer levels, so smooth gradients may
show slight bands. A matrix that turns the picture grey can't be undone.

**On MagicOS,** a freshly started mirror can have wrong colours for a moment even with this correction: see
[the first frames of a mirror](../../devices/honor/honor-magicos-first-captured-frames-tinted.md).

## Tested on

- ▤ Lenovo TB710FU with Chrome 154 for Linux as the receiver, in October 2026. Turning both settings off
  follows from the measurements, but wasn't tested as a remedy.
- ▤ Lenovo TB522FU, Android 16, with xp's mirror of the screen, in November 2026: white was (255, 218, 159) with
  Night Light on, and between (255, 228, 190) and (255, 236, 212) with it off. The inverse gave (255, 255, 255).
- 📱 OPPO CPH2343, Android 13, isn't affected: switching Eye comfort on left the capture unchanged, because
  ColorOS tints in the display hardware.

## References

- [scrcpy](https://github.com/Genymobile/scrcpy) informed the design of xp's screen mirroring. The colours
  were measured in xp's own captures.

**Also searched as:** orange screen share
