---
devices: [TB336FU]
component: Android LinearLayout, baseline alignment
status: workaround-tested
---

# Opening or updating a list takes a third of a second because nested LinearLayouts measure each row many times

▤ Lenovo TB336FU · Android 15 (ZUI 17) · MediaTek MT6835 · Mali-G57

- **Symptom:** a page with only 16 rows freezes for 340–530 ms when it opens or when a row is added.
- **Cause:** a horizontal `LinearLayout` lines up the baselines of its children by default. For that it measures a child with
  width 0 and a weight an extra time, at the child's natural width. Every such layout around it repeats the work, so each row
  was measured about 13 times.
- **Fix:** in the app: call `setBaselineAligned(false)` on horizontal layouts with weighted children, and give the outermost
  layout an exact size.

## What to do

1. Turn baseline alignment off, in code or with `android:baselineAligned="false"`. Do it at every level, because the
   extra passes multiply. If the children are centred vertically, nothing moves.
2. Keep it on where texts of different sizes must share a baseline.
3. Make sure the root of the page isn't measured at its natural width first. In a custom root, turn an `AT_MOST` width or
   height into `EXACTLY` in `onMeasure` before calling `super`. Do this only for a page that fills its window.

## How to check

Put `Trace.beginSection` and `endSection` around `onMeasure` of the row's view, and record a
[Perfetto](https://perfetto.dev/docs/) trace while the page opens. Count the sections inside one `performTraversals`. There
should be a few per row, not a dozen.

## Details

| 16 rows | Before | After both changes |
|---|---:|---:|
| Row measurements in one pass over the page | 756–820 | 34–64 |
| Slowest frame when opening the page, adding a card or removing many | 340–530 ms | 55–110 ms |

The two changes were made together, so their shares aren't known. In the final version, which had other changes too, opening
the page still had one frame of 133 ms. It built its rows three times while opening.

If a page is busy all the time, not only when it changes, look for
[an endless animation](blinking-view-animation-keeps-cpu-core-busy.md).

## Tested on

- xp's settings, built in code from nested `LinearLayout`s, on the TB336FU on 2 December 2026. No other device was measured.

**Also searched as:** `layout_weight` · jank · slow frame · nested weights
