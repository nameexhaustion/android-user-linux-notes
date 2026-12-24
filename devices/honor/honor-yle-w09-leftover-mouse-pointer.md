---
devices: [YLE-W09]
component: Android's pointer display on MagicOS with an extended monitor
status: observed
---

# A mouse pointer stays on the tablet's screen after a virtual mouse is removed on the Honor YLE-W09

▤ Honor YLE-W09 · Android 16 (MagicOS 10), with a monitor in Extend mode

- **Symptom:** a mouse pointer is visible on the tablet's own screen, although no mouse is connected. It was
  left by a remote-control app that had used a virtual mouse on the monitor.
- **Cause:** Android removed the mouse but kept its pointer. Why is unknown.
- **Fix:** none confirmed. In the app: don't create a virtual mouse, and inject the mouse events for the
  display you mean. This wasn't checked against the fault.
  - **Workarounds for users:** connect another mouse and remove it again, which may clear the pointer. That worked once with
    a virtual mouse, going by Android's input state.

![A monitor and a tablet with no mouse connected. A mouse pointer is still shown on the tablet. Expected: no pointer on either screen.](assets/leftover-mouse-pointer.svg)

*Illustration. The red ring marks the pointer. Its position is invented.*

## What to do

**In an app that creates virtual mice** through `uinput`, there are two ways out. Neither has been checked
against this fault on the tablet:

- After removing your mouse, register a second one that isn't tied to a display, and close it after a moment.
  In the probe it was open for about 1 s. A pointer can show on the monitor meanwhile.
- Don't create a virtual mouse at all. Inject the mouse events for the display you mean, and draw the pointer
  in the remote viewer. xp now does that.

**On the tablet:** connect a mouse and disconnect it again. A real mouse was not tried.

## How to check

Run `adb shell dumpsys input`. The fault is there if no mouse is listed among the devices, but
`MousePointerControllers` still has an entry, here with `Pointer Display ID: 0`, the tablet's own screen.

Don't rely on `screencap`. Its picture showed no pointer.

## Details

- The virtual mouse was tied to the monitor, but its pointer appeared on the tablet's screen. The app noticed
  this and removed the mouse.
- Android's display topology linked the tablet and the monitor. A pointer kept for the linked displays is a
  guess that wasn't checked in any source.
- While the second mouse was open, the only pointer was on the monitor. After it closed, the list was empty
  and stayed so.
- In a test three days earlier, removing the virtual mouse did remove its pointer. What differed is unknown.

## Tested on

- Seen on one tablet, on 4 December 2026. The clearing was read from `dumpsys input`, not seen on
  the screen.
- The Android version is the one noted that day. Other notes from the same week say Android 17 (MagicOS 11).
- The Lenovo TB522FU and Samsung SM-S731B on Android 17 put such a mouse's pointer on the monitor, as asked.
  Whether they leave one behind was not checked.

**Also searched as:** cursor · stuck pointer · PointerChoreographer · DisplayTopologyGraph · extended display
