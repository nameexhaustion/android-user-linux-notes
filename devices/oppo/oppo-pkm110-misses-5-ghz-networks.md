---
devices: [PKM110]
component: ColorOS Wi-Fi channel list
status: observed
---

# OPPO Reno13 doesn't find a 5 GHz Wi-Fi network that other devices see

📱 OPPO PKM110 · Android 16 (ColorOS 16, Chinese version) · Dimensity 8350

- **Symptom:** a 5 GHz network doesn't appear in the phone's Wi-Fi list, while a tablet beside it
  connects.
- **Cause:** the phone doesn't scan channels 120, 124, 128 and 144. Why this version leaves them out is
  unknown.
- **Fix:** none known.
  - **Workarounds for users:** set the access point to another channel, such as 36–48. That should help, but this wasn't
    tested.

## What to do

Look up the channel of your network in the access point's settings. If it is 120–128 or 144, or the
channel is chosen automatically, set a fixed channel outside those. A 2.4 GHz network isn't affected by
the missing 5 GHz channels.

## How to check

```sh
adb shell dumpsys wifiscanner | grep -A3 'Available channels'
```

Compare the list with the access point's frequency. The phone lacked 5600, 5620, 5640 and 5720 MHz.

## Tested on

- 📱 OPPO Reno13 (PKM110) with a Chinese system, 29 October 2026, one
  access point on 5600 MHz.
- Not affected: ▤ Honor YLE-W09 in the same place scans all four. Channels 120–128 are shared with weather
  radar, which many countries restrict, but that wasn't shown to be the reason. The phone's Wi-Fi country setting may matter too.

**Also searched as:** DFS · channel 120 · channel 124 · channel 128 · channel 144 · Wi-Fi not found
