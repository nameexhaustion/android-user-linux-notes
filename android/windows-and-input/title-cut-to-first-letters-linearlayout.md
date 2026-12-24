---
component: Android LinearLayout, a title added in code
status: observed
---

# A centred title shows only its first letters, such as "Con" for "Connecting…", in an Android LinearLayout

Android's view system · device not recorded · source read for Android 15

- **Symptom:** a loading screen shows a spinner and below it only the start of the title: "Con" instead of
  "Connecting…".
- **Cause:** the title was added without layout parameters. The layout then makes it as wide as the spinner,
  but keeps the height for one line. The text wraps, and only its first line is visible.
- **Fix:** in the app: add the title with `WRAP_CONTENT` for both width and height. This compiles, but wasn't
  looked at on a device.

![A spinner with a title below it. In a column as wide as the spinner, only the letters Con are visible. In a column as wide as the text, the title reads Connecting.](assets/title-cut-to-spinner-width.svg)

*Illustration, drawn to the layout's sizes: a 32 dp spinner and a 16 sp title. The dashed line marks the column.*

## What to do

It takes three things together: a vertical `LinearLayout` that wraps its content, a child of fixed width, and
a `TextView` added with `addView(title)` alone.

```java
column.addView(title, new LinearLayout.LayoutParams(
        ViewGroup.LayoutParams.WRAP_CONTENT, ViewGroup.LayoutParams.WRAP_CONTENT));
```

Look at every state of such a screen. A longer line below the title widens the column and hides the
fault, so it can show only when that line is short or missing.

## How to check

Turn on **Show layout bounds** in the developer options. The title's box is as wide as the spinner and one
line high.

## Details

1. A vertical `LinearLayout` gives a child without parameters
   [the parent's width](https://github.com/aosp-mirror/platform_frameworks_base/blob/android-15.0.0_r1/core/java/android/widget/LinearLayout.java#L1991-L1996),
   not that of its own content.
2. The column wraps its content, so it takes its width from the children that have one of their own. Here that
   is only the spinner.
3. It then measures the title
   [again at that width, with the height from the first pass](https://github.com/aosp-mirror/platform_frameworks_base/blob/android-15.0.0_r1/core/java/android/widget/LinearLayout.java#L1087-L1121).

How many letters fit depends on the font.

## Tested on

- Seen in xp. The cause comes from reading the app's code and Android 15's source.
  It was not reproduced on a device.
- The corrected title compiles, but nobody has looked at it with large text or in a narrow window.

**Also searched as:** TextView cut off · text truncated · `MATCH_PARENT` · ProgressBar · forceUniformWidth
