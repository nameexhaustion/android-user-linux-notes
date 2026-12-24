---
devices: [LDY-AN00]
component: "Wi-Fi hotspot, automatic 5 GHz channel choice (DFS)"
status: observed
---

# No device can see the 5 GHz hotspot of an Honor phone

📱 Honor LDY-AN00 · MagicOS 11 · MediaTek MT6993

- **Symptom:** you set the phone's hotspot to 5 GHz, and its name doesn't show up on any device. With 2.4 GHz it
  appears at once.
- **Cause:** the phone picked a channel that weather and military radar may use. The rules require it to listen for
  radar on such a channel for 60 seconds before it sends anything.
- **Fix:** none known.
  - **Workarounds for users:** turn the hotspot on and wait for more than a minute. Turn the phone's own Wi-Fi off first.

## What to do

- **Don't turn it off and on again.** Each time, the wait starts from zero.
- **If the hotspot settings offer a channel,** choose one from 149 to 165, where they are allowed. Those need no radar
  check. This wasn't tried.
- **If the hotspot ends up on 2.4 GHz,** disconnect the phone from its own Wi-Fi network. In this test, the
  hotspot moved from 5 to 2.4 GHz a second or two after the phone joined a 6 GHz network. Probably both share one radio.

## How to check

`adb shell dumpsys wifi` shows the hotspot's frequency once it sends. Before that, there is none. Frequencies from
5260 to 5720 MHz (channels 52 to 144) are the ones with a radar check.

## Details

| Attempt | Channel | Result |
|---|---|---|
| First | 108 (5540 MHz) | Turned off after 23 seconds, never seen by any device |
| Later, with the phone's Wi-Fi off | 100 (5500 MHz) | Began to send after exactly 60 seconds; a device connected |

The rules differ between countries. With this phone's country setting, 16 of the 21 channels it could choose from needed
the check. In Europe, channels 120 to 128 need 10 minutes.

## Tested on

- One phone in one evening, on 23 October 2026. Phones of other makers follow the same radar rules, but weren't tried.

**Also searched as:** SoftAp · hotspot not visible · channel 100 · channel 149 · tethering
