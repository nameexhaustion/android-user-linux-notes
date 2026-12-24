---
devices: [CPH2343]
component: Android camera service
status: workaround-tested
---

# The camera picture freezes when a second app opens the same camera

📱 OPPO CPH2343 · Android 13 (ColorOS 13)

- **Symptom:** a running camera picture stops as soon as another app opens the camera.
- **Cause:** Android gives the camera to one app at a time. The newcomer takes it, and the first app gets
  no more frames.
- **Fix:** in the first app: wait until Android reports the camera free, check again just before reopening, and
  carry on with the same stream.
  - **Workarounds for users:** close the other app.

## What to do

1. When you lose the camera, keep your viewer's stream open and stop sending frames.
2. Listen to
   [`CameraManager.AvailabilityCallback`](https://developer.android.com/reference/android/hardware/camera2/CameraManager.AvailabilityCallback).
   Don't poll.
3. Before reopening, check the latest report. Android can call the camera available during the handover
   and unavailable again 11 ms later. An app that reopens on that first report takes the camera back from
   the newcomer.

Another app can still take the camera between your check and the open, so handle a failed open too.

## How to check

Count frames in both apps while the second one opens and closes the camera.

| Second app | Its frames | First stream while it ran | First stream resumed after release |
|---|---:|---|---:|
| Same priority, in the background | 73 | Stopped | 98 ms |
| In the foreground | 80 | Stopped | 64 ms |

Before the recheck in step 3, the background app lost the camera without receiving a frame.

## Tested on

- The front camera of the CPH2343, one run of each kind. The first stream's count was watched for
  1.2 seconds while the other app held the camera.

**Also searched as:** onCameraAvailable · CameraService · PipeWire · eviction · camera in use · `ERROR_CAMERA_IN_USE`
