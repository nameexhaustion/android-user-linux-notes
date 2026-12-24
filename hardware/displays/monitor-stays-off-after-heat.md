---
devices: [YLE-W09]
component: Android ExternalDisplayPolicy
status: reproduced
---

# External monitor turns off when an Android tablet gets hot and stays off after it cools

▤ Honor YLE-W09 · Android 16 (MagicOS 10) · Snapdragon 8 Gen 5 · Adreno 829

- **Symptom:** a USB-C monitor goes black under heavy load. The tablet still lists it, but the picture
  doesn't return when the tablet has cooled.
- **Cause:** Android disables external displays when the skin temperature reaches the critical level,
  which is 48 °C on this tablet. On this tablet nothing enabled them again.
- **Fix:** in Android's `ExternalDisplayPolicy`: enable the displays again once the tablet is below the
  critical level. This follows from the source and wasn't tried.
  - **Workarounds for users:** let the tablet cool below the critical level, then enable the display in Settings,
    reconnect the cable, or run `cmd display enable-display`.

![The monitor turns off at 48.06 °C. 35 seconds later the tablet has cooled to 45.60 °C, but the monitor is still off until the command enable-display turns it on.](assets/thermal-dropout.svg)

*Drawn from two of the readings in one run. In it the thermal status was overridden to 0, which didn't prevent the shutdown.*

## What to do

**In Android,** the policy needs a step that enables the displays again below the critical level. Its class
comment describes that, but the code doesn't do it (see [Details](#details)).

**As a user:**

1. Stop the heavy load and wait for the tablet to cool.
2. Enable the display in Settings, or unplug and reconnect it. Over adb, find the display's id and
   enable it:

   ```sh
   adb shell dumpsys display | grep -E 'mDisplayId|mIsEnabled'
   adb shell cmd display enable-display <id>
   ```

   The command returns 0 even while the tablet is still too hot, and the display then stays off. Run it
   again later. It worked at 45.60 °C, about 35 seconds after the monitor went off.

**To prevent it,** keep the skin sensor well below the critical level: reduce the load, remove the case
or add a fan. On this tablet about 43 °C is a sensible target, because above it touches briefly
[lift the CPU limits](../../devices/honor/honor-yle-w09-near-lowest-clocks-at-non-critical-heat.md) and add heat. That
target follows from the measurements and wasn't tested. Overriding the thermal status with
`cmd thermalservice override-status 0` doesn't prevent the shutdown.

## How to check

Turn on the policy's log before you reproduce the fault:

```sh
adb shell setprop log.tag.ExternalDisplayPolicy V
adb logcat -s ExternalDisplayPolicy LogicalDisplayMapper
```

This fault logs `External display is currently not allowed and is getting disabled.` followed by
`SetEnabled on display <id>: false`. Logging on this tablet stops at times, so a missing line proves
nothing. `dumpsys display` then shows the monitor with `mIsEnabled=false`.

| What you see | Cause |
|---|---|
| Monitor stays off, `mIsEnabled=false`, skin at the critical level | This fault |
| Black for 65 ms to 9 s, then back by itself | [A refresh rate change](../../devices/honor/honor-magicos-switches-monitor-refresh-rate.md) |
| Hotplug disconnect, a new display id on return, thermal status 0 | The USB-C link failed |

## Details

AOSP's
[ExternalDisplayPolicy](https://android.googlesource.com/platform/frameworks/base/+/refs/tags/android-16.0.0_r1/services/core/java/com/android/server/display/ExternalDisplayPolicy.java)
listens to the skin sensor and calls `disableExternalDisplays()` when its status becomes critical. Its
class comment says that displays are enabled again below that level, but in Android 16 the handler has no
such step: falling below critical only allows enabling again.

| Time | Event |
|---|---|
| 16:04:06.1 | MagicOS sets its lowest CPU limits again |
| 16:04:16.1 | The skin sensor reads 48.22 °C |
| 16:04:16.9 | The display is disabled, before Android's own thermal status changes |

In the three episodes that were watched, the monitor went off 0.8–2 seconds after the first critical
reading. The skin sensor lags: it peaked at 48.1–48.7 °C, 8–14 seconds after the CPU limits had returned.
An `enable-display` command at 48.27 °C returned 0 without effect. HDMI audio stayed routed to the
disabled monitor.

## Tested on

- ▤ Honor YLE-W09, MagicOS on Android 16, 13 November 2026, with an all-core load, touches and a USB-C
  monitor.
- Four earlier dropouts weren't watched, so their cause isn't confirmed.
- No other device was heated to its critical level. The policy is part of AOSP, so others may behave the
  same at their own thresholds, which `dumpsys thermalservice` lists.

**Also searched as:** black monitor · overheating · High temperature
