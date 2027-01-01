---
devices: [SM-X610]
component: xp video detection and refresh-rate requests
status: workaround-tested
---

# The panel drops from 90 to 60 Hz while you scroll a page with no video

▤ Samsung SM-X610 · Android 16 (One UI 8.5) · Exynos 1380 · Mali-G68

- **Symptom:** a few swipes into a long page in Chrome for Linux, the panel switches to 60 Hz and
  scrolling slows to about 30 frames per second.
- **Cause:** xp mistook the regular frames of slow scrolling for a 30 fps video playing on its own.
  It asked Android for 60 Hz so each video frame would last two refreshes.
- **Fix:** for three seconds after input to a window, require a decoder or presentation timer to
  confirm video before lowering the refresh rate.

## What to do

Track the last input to each window. Give the user time for the next swipe before letting
frame timing alone trigger a switch to a video rate. Keep following confirmed video throughout.

For example, xp waits three seconds. Each touch, mouse drag, wheel or other scroll event, or
key press in that window restarts the wait. Captured mouse movement counts even with no button down.

For confirmed video playing alone, xp normally requests the lowest available whole multiple of the video's frame
rate. It requests the highest one, up to 120 Hz, when something else draws too, or during the boost: a short time
after pointer or other input in which xp asks for a fast rate. One exception is 24 fps video playing alone, where
xp prefers 60 Hz over 120 Hz to save power at the cost of some smoothness.

On a screen with only 60 and 90 Hz modes, mistaking scrolling for 60 fps video
still makes xp request 60 Hz during the boost. The boost lasted one second in
the tests below and now lasts three. Ordinary mouse hover restarts only the boost, not the wait above.

## How to check

As you swipe, compare the refresh rate your app requests, the panel's active rate in
`adb shell dumpsys SurfaceFlinger --scheduler` and the number of frames the page draws per second.
If the app asks for a lower rate and the panel follows, check what the app took for video.

In xp, run `adb logcat -s xp-refresh` to see the requested mode and why xp chose it.

- **90 to 60 Hz:** look for `mode 60.0 Hz` and `video 30000 mHz alone` on the same line.
  In one run the panel switched about eight seconds into the swipes. Chrome went from 36–38 to 29–30 fps.
  If each frame takes two refreshes, the switch cuts the most Chrome can show from 45 to 30 fps.
- **Steady 90 Hz:** Chrome also scrolled slowly while xp asked for 90 Hz and the panel delivered it.
  Check [which window layers the GPU has to draw](covered-layers-slow-window-composition.md).

## Tested on

- Chrome for Linux in xp on the SM-X610, 3–4 December 2026. The builds tested with this change
  also [reduced the number of layers](covered-layers-slow-window-composition.md). The tests didn't
  isolate how much the input change alone improved scrolling.
- Before the first input, or after three seconds without any, a page can still trigger a switch.
  In one of three runs with the first fix, the page's own animation loop looked like a 60 fps
  video before anyone touched it, and the panel went to 60 Hz.

**Also searched as:** UnsureVideoVote · preferredDisplayModeId
