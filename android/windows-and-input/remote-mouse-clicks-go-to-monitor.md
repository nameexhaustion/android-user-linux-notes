---
devices: [SM-S731B, TB522FU]
component: Android's virtual mice (uinput) with a second display
status: workaround-tested
---

# Remote control clicks land on the monitor, or no mouse pointer shows there

📱 Samsung SM-S731B · Android 17 (One UI 9), DeX on a monitor<br>
▤ Lenovo TB522FU · Android 17 (ZUXOS), extended to a monitor

- **Symptom:** you control a phone remotely while it is connected to a monitor. Touches work on the phone's
  screen, but mouse clicks go to the monitor. Or clicks reach the monitor, but no pointer shows there.
- **Cause:** a virtual mouse belongs to no display unless the tool says which. Android then sends a mouse to its
  default mouse display, which is the monitor in DeX. A virtual drawing tablet went to the phone's own screen.
- **Fix:** in the remote control tool: tie the virtual device to the display you show before you create it, or
  inject the clicks with a display number.

## What to do

**To get Android's own pointer,** associate the input device's port with the display's unique ID, then create the
device. This needs a permission that the adb shell had on both devices.

1. Give each session its own port name.
2. Before you rely on the device, wait until Android reports it on the right display. That took 43 ms on the
   tablet and 87 ms on the phone.
3. Remove the association when the session ends. Android doesn't do that when your tool dies.

**To only deliver clicks,** inject the events with the display's number. `adb shell input mouse -d 0 tap <x> <y>`
does this for the built-in screen. Android's pointer doesn't move, so draw your own.

**Don't mix the two in one click.** When the virtual mouse moved during an injected press, Android cancelled the
press, and the click was lost.

If the pointer is in the right place but one app ignores the clicks, see
[clicks do nothing](clicks-do-nothing-without-button-press-event.md).

## How to check

Run `adb shell dumpsys input` while the tool is connected:

- `Default mouse displayId` is where a mouse without a display goes. It was 20, the monitor, on the phone in DeX.
- `Pointer Display ID` shows where the pointer is.
- `Canceling pointers for device` in `adb logcat` marks a lost press.

## Details

On the phone, the virtual drawing tablet first mapped to the built-in screen while the tool showed the monitor.
With the association, the pointer appeared on the monitor in the two places tested.

Android's source has the same rule: a mouse goes to its associated display, or else to the default mouse
display.

## Tested on

- SM-S731B and TB522FU, November and December 2026, with the remote control of xp. On the TB522FU only the
  missing pointer was reported.
- On the phone's own screen, the clicks in the final test were injected, because a real mouse was connected.
  A click from the associated virtual mouse wasn't tried there.
- 📱 OPPO CPH2343 with Android 13 wasn't affected. The tool always injects there.

## References

- Android: [PointerChoreographer.cpp](https://android.googlesource.com/platform/frameworks/native/+/refs/heads/main/services/inputflinger/PointerChoreographer.cpp),
  `getTargetMouseDisplayLocked`, read on 22 December 2026

**Also searched as:** input port · no cursor · scrcpy · Galaxy S25 FE
