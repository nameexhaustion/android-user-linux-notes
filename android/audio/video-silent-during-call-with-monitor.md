---
component: Android's communication device during calls
status: observed
---

# Videos go silent when you join a call with a monitor connected

Android, with an HDMI monitor that has no speakers · device model not recorded

- **Symptom:** you join a voice call and the sound of a video stops, although Android's output is set to
  the tablet's speaker.
- **Cause:** the call app chose the monitor as the device for the call. Android moves other media to that
  device too, over the user's choice, and this monitor has no speakers.
- **Fix:** in the call app: prefer headsets, then the built-in speaker, and choose HDMI last. A repeat of the
  call with this order isn't recorded.
  - **Workarounds for users:** use a headset, or unplug the monitor for the call.

## What to do

When you pick a device for `AudioManager.setCommunicationDevice`, use this order: a Bluetooth headset, a
hearing aid, a wired or USB headset, headphones, the speaker, and only then HDMI, line out or a Bluetooth
speaker. Android lists HDMI as a possible device even if the monitor can't play sound. Let the user
choose another one.

Clear the communication device when the call ends.

## How to check

`adb shell dumpsys audio` shows the communication device during the call. If it is HDMI, this is the
cause.

## Tested on

- Discord for Linux in xp, which chose the call device itself. Discord's Android app chose the speaker on
  the same setup.
- The new order was written for this fault. A repeat of the call with the monitor isn't recorded.

## References

- AOSP: [Engine.cpp](https://android.googlesource.com/platform/frameworks/av/+/refs/heads/main/services/audiopolicy/enginedefault/src/Engine.cpp), the default audio policy, routes media like the call while a call is active.
  Device makers can use their own policy.

**Also searched as:** `MODE_IN_COMMUNICATION` · no sound
