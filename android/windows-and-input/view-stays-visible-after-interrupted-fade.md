---
devices: [TB522FU]
component: Android's transition framework (android.transition.Fade, Visibility)
status: observed
---

# A view set to GONE stays visible after a Fade transition is cut short

▤ Lenovo TB522FU · Android 17 (ZUXOS 2.5)

- **Symptom:** a section that was closed with an animation still takes up its full height. The row around it is stretched,
  with blank space below its content.
- **Cause:** to fade a view out, Android makes it visible again and hides it when the animation ends. If the animation is
  cancelled, Android doesn't hide it. What cancelled it here wasn't found.
- **Fix:** in the app: when the transition ends or is cancelled, set the visibility of each view again. The change was built,
  but not tried on the device.

## What to do

Keep the intended state in your own data, not in the views. Then apply it after every transition:

```java
transition.addListener(new TransitionListenerAdapter() {
    @Override public void onTransitionEnd(Transition t) { settle(); }
    @Override public void onTransitionCancel(Transition t) { settle(); }
});

void settle() {
    section.setVisibility(open ? View.VISIBLE : View.GONE);
    section.setTransitionAlpha(1f);     // in case the fade stopped half-way
}
```

- If a newer transition is already running, leave the views to that one. Otherwise you cut its fade short.
- Also call `settle()` after a delay a little longer than the animation, in case neither callback comes. Multiply the delay by
  the system's animation scale (`Settings.Global.ANIMATOR_DURATION_SCALE`).

## How to check

Run `adb shell dumpsys activity top` while the layout is wrong and find the closed view in the view hierarchy. The first letter
of its flags is `V` for visible, `I` for invisible and `G` for gone. With this fault it is `V`, although the app set it to
`GONE`.

## Details

**What was seen.** In xp's system monitor, two tiles filled the height of the list after a section was closed. The closed
section was still visible under its tile and measured about 2600 pixels high.

**What Android's source says.** For a view that becomes `GONE`,
[`Visibility.onDisappear`](https://android.googlesource.com/platform/frameworks/base/+/refs/tags/android-16.0.0_r1/core/java/android/transition/Visibility.java)
sets it to `VISIBLE` and adds a listener that hides it at the end. After `onAnimationCancel`, that listener no longer does so.
The code is the same in `android-13.0.0_r1` and `android-17.0.0_r1`, so this shouldn't be special to Lenovo. A new transition
can cancel the running animation of the same view.

**What is assumed.** That a cancelled fade caused this case follows from the source and the view's state. The cancellation
itself wasn't recorded. A second tap during the closing animation, or the window being hidden, are the likely triggers.

## Tested on

- ▤ TB522FU, 8 December 2026: seen once, in a narrow upright window.
- Not tested: triggering it on purpose, other devices, and the separate AndroidX transition library.

**Also searched as:** TransitionManager · beginDelayedTransition · setTransitionVisibility · stretched row · collapsed section · animation interrupted
