---
devices: [YLE-W09]
component: MagicOS display policy
status: workaround-tested
---

# The Honor MagicPad 4 (YLE-W09) ignores an app's refresh rate request

▤ Honor YLE-W09 · Android 17 (MagicOS 11)

- **Symptom:** on **Dynamic**, an app asks for 120 Hz and Android's display manager picks the
  120 Hz mode. The screen still runs at 60 Hz. On **High** in a dim room the screen can stay
  at 120 Hz when the app asks for 60 Hz.
- **Cause:** MagicOS can override an app's request by limiting the range directly in Android's
  compositor, SurfaceFlinger. The result depends on the refresh rate setting, the app in front,
  the screen brightness and the light in the room. On Dynamic, SurfaceFlinger allowed only 60 Hz
  for xp although Android's display manager picked 120 Hz. The dim room readings on High fit
  a separate request MagicOS can send to hold the screen at 120 Hz even with 60 Hz allowed.
- **Fix:** no way known for an app to override MagicOS's limits.
  - **Workarounds for users:** on **High**, [turn the app's switch on](#what-to-do) to allow
    higher rates, or off to limit the screen to 60 Hz.

## What to do

Open **Settings → Display & brightness → Refresh rate → High → Manage apps using high refresh rate**.
Find the app in the list. If several xp instances are installed, select the instance in use.
The switch was tested with one app (xp) in a dim room.

- **On** allowed 60–120 Hz, with no guarantee of 120 Hz.
- **Off** held the screen at 60 Hz even when the app asked for 120 Hz. The tablet stayed on High.

Turning the switch back on restored the range. With the app idle, the screen ran at 120 Hz with
the switch on and 60 Hz with the switch off. The render rate was 60 Hz either way. Other entries
weren't tested. The earlier tests below didn't record the switch positions.

## What rate each setting gives

- **Asking for 120 Hz gets only what MagicOS allows.** In xp, wheel input that asked for 120 Hz got 60 Hz on Dynamic
  and Standard, 90 Hz on Medium and 120 Hz on High ([the runs](#what-an-apps-request-got-in-xp)).
- **Standard** held every app tested at 60 Hz.
- **On the other settings the app in front matters.** The rates also differed between a dim room and bright light for
  some apps, though the runs can't fully separate light from other differences.
- **A swipe can raise the rate.** On Dynamic it did for Honor's Settings and Home in both rooms and for Chrome in
  bright light, but not for xp.

The table gives the screen's rate in Hz for each app **after 10 seconds idle → during a swipe**. A single number means
no change. The dim room gave 13–16 lux at the tablet's light sensor with the screen at 94–114 nits (the
brightness MagicOS reports), bright light 2,426–25,940 lux and 190–229 nits.

| Setting | Light | xp | Android's Chrome | Honor's Settings | Home |
|---|---|---:|---:|---:|---:|
| Dynamic | Dim | 60 | 90 | 90 → 120 | 90 → 120 |
| Dynamic | Bright | 60 | 60 → 90 | 90 → 120 | 90 → 120 |
| Standard | Dim | 60 | 60 | 60 | 60 |
| Standard | Bright | 60 | 60 | 60 | 60 |
| Medium | Dim | 90 | 90 | 90 | 90 |
| Medium | Bright | 60 → 90 | 60 → 90 | 90 | 60 → 90 |
| High | Dim | 120 | 120 | 60 → 165 | 90 → 120 |
| High | Bright | 60 → 120 | 60 → 120 | 165 | 90 → 120 |

The **render rate**, how often Android draws, matched the screen's rate except on **High in the dim room**: there xp
and Chrome drew at 60 Hz on a 120 Hz screen while idle, and at 120 Hz during the swipe.

An [earlier run that only switched between the apps](#after-a-switch-to-each-app) gave the same idle rates in every
cell. A test with xp already in front did not: in the dim room it got 60 Hz on Medium, not 90 Hz.

## What to check

Keep the app in front. Check once while scrolling and again after the picture has been still for
a few seconds. Check again a few seconds after switching apps, too: in the dim room xp briefly got 120 Hz on
Dynamic and Medium just after the switch.

```sh
adb shell settings get secure hw_screen_freq
adb shell dumpsys window
adb shell dumpsys display
adb shell dumpsys SurfaceFlinger --displays
adb shell dumpsys SurfaceFlinger
```

The first command gives the [setting number](#where-magicos-sets-the-limits). Compare the focused
window's `preferredDisplayMode` with `baseModeId` in the built-in screen's `mDisplayModeSpecs`.

Read the actual rate in SurfaceFlinger. Under `--displays`, look for `activeDisplayMode` and
`renderRate`. In the full dump, `displayManagerPolicy` gives the allowed range and
`activeFrameRateMode` gives both rates. For instance, `fps=60.00 Hz` with `vsyncRate=120.00 Hz`
in `modePtr` means 60 Hz for drawing and 120 Hz for the screen.

## Where MagicOS sets the limits

MagicOS 11 lists the rates in `/product_h/region_comm/oversea/xml/agp_config.xml`. Find the
setting in `setting_config`, then look up the profile number in `custom_ploy`. Each cell gives the
profile number and the range in Hz. A dash means there's no entry for that package.

| Refresh rate setting | Default for apps | Chrome | Honor's Settings | Home |
|---|---|---|---|---|
| Dynamic (2) | 2 (60) | 21 (60–90) | 25 (90–120) | 25 (90–120) |
| Standard (0) | 2 (60) | — | — | — |
| Medium (3) | 21 (60–90) | — | 3 (90) | — |
| High (1) | 22 (60–120) | — | 24 (60–165) | 25 (90–120) |

Honor's `libagp.so` starts with `app_default`. A non-zero profile for the kind of app overrides
the default. A non-zero profile for the package in `app_pkg_list` wins over both. The user's
choices and a saved lookup can also affect the result. There's no package entry for the xp
instance tested or for the base package `dev.nxs.xp`. How MagicOS classifies xp is unknown.

A later trace of Android's Binder calls (`atrace -t 10 -b 16384 aidl binder_driver`) showed Honor's
`AGPService` calling SurfaceFlinger's `setDesiredDisplayModeSpecs` directly. A separate call
matched `SetScreenSrrRate`, used for the [low light rule](#light-and-brightness).
The trace shows neither the arguments nor which request took effect.

### Light and brightness

Profiles 21, 22, 24 and 25 have `lightLimit="1"`. When MagicOS can convert the screen brightness
to nits, the rule for dropping to 60 Hz requires **at least 110 lux** at the sensor and
**at least 100 nits** on the screen from 90 or 120 Hz, **320 nits** from 144 or 165 Hz.
These are the firmware's thresholds. The exact switching points weren't measured.

A separate request for 120 Hz (`LOW_BRIGHTNESS`) can leave the bottom of the range at 60 Hz.
That fits the [readings with xp idle on High](#brightness-and-light-with-xp-idle-on-high), though the request wasn't
traced during that test.

## Why keep the higher rate in dim light?

One possible reason is flicker. [Android's display settings](https://android.googlesource.com/platform/frameworks/base/+/android17-release/core/res/res/values/config.xml#6052)
explain how the same dark grey can look a little lighter at one rate than at another. The change
is easier to see in a dim room. [Google's Pixel 4 XL (coral)](https://android.googlesource.com/device/google/coral/+/f9283b3aef2d558a8a43b7dc1b7f17cd173976b9/coral/overlay/frameworks/base/core/res/res/values/config.xml#196)
defaults to 90 Hz in low light. The [OLED Association](https://www.oled-a.org/samsungrsquos-implementation-of-vrr-on-ltpo-panels_020720.html)
reports that Samsung's Galaxy Note20 Ultra stays at 120 Hz below 40 lux. Honor's reason is unknown.

## Details

### What an app's request got in xp

Tiny mouse wheel movements sent over adb to xp's Linux desktop triggered a request for 120 Hz.
Whether anything visibly scrolled wasn't checked. In a dim room the setting was varied with xp
already in front. In bright light the wheel movements came about two seconds after a switch to xp
from another app.

In both runs, on **all four settings**, the window's `preferredDisplayMode` and the display manager's `baseModeId`
were both 4 (120 Hz) during wheel input and 1 (60 Hz) afterwards. The screen ran at these rates:

| What xp asked for | Dynamic | Standard | Medium | High |
|---|---:|---:|---:|---:|
| 120 Hz, either run | 60 Hz | 60 Hz | 90 Hz | 120 Hz |
| 60 Hz, dim room | 60 Hz | 60 Hz | 60 Hz | 120 Hz |
| 60 Hz, bright light | 60 Hz | 60 Hz | 60 Hz | 60 Hz |

In the dim room with xp already in front, both the screen and render rates stayed at 120 Hz on High and both dropped
to 60 Hz on Medium.

### After a switch to each app

One run was in a dim room (15–17 lux, screen at 71–78 nits), one in bright light (over 6,000 lux, screen at
210–229 nits). Readings came at 10 and 12 seconds after the switch in the dim room and at 9 and 11 seconds in bright
light, and each pair agreed. The [rates](#what-rate-each-setting-gives) were those of the idle readings above. The
render rate matched except on High in the dim room, where xp and Chrome both gave 60 Hz for drawing.

The input after the switch to xp differed. The dim run used a mouse move and the bright run tiny wheel movements, so
these runs leave the effect of light alone unclear. On High, Settings got 60 Hz in the dim run and 165 Hz in the bright one.
The reason is unknown.

### Injected swipes

Each cell of the [table](#what-rate-each-setting-gives) covers one 80-pixel swipe over 1.5 seconds with
`adb shell input touchscreen swipe`. The test used a different window of the same xp instance from the mouse wheel
test. The per-app switches stayed unchanged. xp asked for 120 Hz, and Android picked that mode.

At the first reading after the swipe command returned, both rates were back at the idle values except on Home on High.
In both rooms Home still gave 120 Hz then and 90 Hz about five seconds later.

The samples give neither the duration of the boost nor the number of frames the app drew. App requests and frame
rate hints also changed. No matching MagicOS touch messages appeared in the filtered log. A separate system timer
for touch isn't established by these readings.

### Finger swipes

**Finger swipes gave the same rates in xp in bright light.** A separate check used repeated
finger swipes for 10 seconds per setting. Excluding the first 3 seconds after each switch,
the screen and render rates both varied between 60 and 120 Hz on High and between 60 and
90 Hz on Medium. On Dynamic and Standard both stayed at 60 Hz even when xp asked for 120 Hz.

### Brightness and light with xp idle on High

With xp idle on **High**, the window asked for exactly 60 Hz and SurfaceFlinger allowed 60–120 Hz
throughout the run in bright light.

| Light at the tablet | Screen brightness | Screen | Render rate |
|---|---:|---:|---:|
| Over 6,000 lux | 407 nits | 60 Hz | 60 Hz |
| Over 6,000 lux | 65 nits | 120 Hz | 60 Hz |
| Over 6,000 lux | 229 nits | 60 Hz | 60 Hz |
| About 18 lux | 229 nits | 120 Hz | 60 Hz |

At 229 nits the screen ran twice as fast in the dim room as in bright light.
Read the screen brightness in `adb shell dumpsys powergenius DisplayCtrlManager`
(`CurrentBrightnessNit`) and the latest ambient light sensor reading in `adb shell dumpsys sensorservice`.
Turning up the brightness brought the screen down to 60 Hz in bright light. Whether that saved
any power wasn't measured.

### Android 16

On **Android 16**, xp also got 60 Hz on Dynamic after Android accepted 120 Hz. Asking again with
`Surface.setFrameRate` didn't help. Chrome got 90 Hz and Settings 120 Hz. On Medium all three
got 90 Hz. Those rates fit the Android 17 profile table above.
No matching Android 16 table was available.
[The 165 Hz seen later on Medium](honor-yle-w09.md#seen-not-explained) is still unexplained.

## Tested on

- ▤ Honor MagicPad 4 (YLE-W09), Android 17, MagicOS 11.0.0.118, on 28 December 2026. The screen
  brightness test used xp on High with no virtual displays.
- The same tablet on Android 16, MagicOS 10.0.0.169, on 19 October and 6 November 2026. The
  effect of light wasn't checked then.

**Also searched as:** touch boost · preferredDisplayModeId · stuck at 60 Hz · idle refresh rate · stuck at 120 Hz · DisplayManager
