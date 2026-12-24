---
devices: [CPH2343]
component: Virtual V4L2 cameras in containers without sysfs and udev entries
status: observed
---

# "Unable to detect what device /dev/video0 is": a camera works in browsers but not in v4l2-ctl

📱 OPPO CPH2343 · Android 13 (ColorOS 13), Ubuntu 26.04

- **Symptom:** `/dev/video0` works in Chrome, Firefox and FFmpeg. `v4l2-ctl -d /dev/video0` stops with "Unable to detect
  what device /dev/video0 is, exiting", and programs that find cameras through PipeWire or GStreamer list none.
- **Cause:** only the device file is there. `v4l2-ctl` also reads the kernel's description under `/sys/dev/char`, and
  PipeWire and GStreamer look for cameras through udev.
- **Fix:** in the container or the program that provides the camera: provide the sysfs entry and udev's data as well
  (not tried).
  - **Workarounds for users:** choose a program that opens the file directly, such as a browser or FFmpeg.

## What to do

| Program | Needs besides `/dev/video0` |
|---|---|
| Chrome, Firefox | Nothing. They take the camera's name from `VIDIOC_QUERYCAP` |
| FFmpeg | Nothing, but `sizeimage` must be exact: it refuses frames of another size |
| `v4l2-ctl --list-devices` | Nothing |
| `v4l2-ctl -d /dev/video0` | `/sys/dev/char/81:0/uevent`, where 81:0 is the device's number |
| GStreamer's device monitor, PipeWire | The device in udev |

A camera offered as a PipeWire node would be another way for programs that use PipeWire. It wasn't tried either.

## How to check

```sh
ls -l /dev/video0                     # shows the two numbers, such as 81, 0
cat /sys/dev/char/81:0/uevent         # should print DEVNAME=video0
udevadm info /dev/video0
```

If only the first works, this is the fault.

## Tested on

- xp's virtual cameras with v4l2-ctl 1.32, 5 October 2026. The message from `v4l2-ctl` was seen. That GStreamer and
  PipeWire don't list the camera follows from how they search, and isn't recorded as a test.
- Docker and Podman were not tested. They may show the host's `/sys`.

## References

- v4l-utils: [`media-info.cpp`](https://github.com/gjasny/v4l-utils/blob/master/utils/common/media-info.cpp)

**Also searched as:** gst-device-monitor-1.0 · libudev · bytesperline
