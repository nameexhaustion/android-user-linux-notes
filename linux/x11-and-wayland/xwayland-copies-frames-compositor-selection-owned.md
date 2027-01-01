---
devices: [YLE-W09]
component: Xwayland, the X11 compositor selection (_NET_WM_CM_S0)
status: timing-tested
---

# Xwayland copies every frame instead of flipping when a program owns the X11 compositor selection

▤ Honor YLE-W09 · Xwayland 24.1.10

- **Symptom:** Xwayland itself uses noticeable CPU while an X11 app scrolls, and every Present completion is `Copy`.
- **Cause:** a program owned the compositor selection `_NET_WM_CM_S0`, and the app's frames were then copied. Without
  an owner they were flipped. Why isn't established.
- **Fix:** none recommended. Leaving the selection unowned cut CPU, but apps then treat the screen as not composited
  and may lose transparency, so xp didn't change its default.

## What to do

If your X11 session doesn't need transparent windows, you can try it with no owner of `_NET_WM_CM_S0`. Check the
windows' looks as well as the CPU.

## How to check

Watch the modes of Present `CompleteNotify` events while the app scrolls. Leave out `NotifyMSC` completions, which
aren't frames and inflate the count.

## Details

ChatGPT's Electron scrolled a local page in a 960 × 1409 rootful Xwayland, in one sequence of owned, unowned,
unowned, owned, 12 seconds each.

| Selection | Copies / flips | Xwayland CPU | App CPU | Together, % of a core |
|---|---:|---:|---:|---:|
| Owned | 723 / 0 | 14.97 | 49.57 | 64.53 |
| Not owned | 0 / 723.5 | 4.70 | 49.06 | 53.76 (16.7% less) |

GPU activity, shared with other processes, rose from 56.0% to 58.9%. It isn't clear what caused that.

**It can also cost more.** In a rootless test with an offscreen window, the app used more CPU without an owner (28–35%
of a core, against 8–9%), because it drew more often.

In a separate test with one start each, ownership also changed the app's window: a depth-32 child window (AR24)
when owned, a plain depth-24 window (XR24) when not. That may explain the difference, but it wasn't isolated.

A different source of copies is
[Mesa Zink reading back the window](../../graphics/mesa/chromium-slow-scrolling-x11-kopper-copies.md).

## Tested on

- The Honor MagicPad 4 (YLE-W09), 28 December 2026, with ChatGPT's Electron. Other apps and X servers weren't tested.

**Also searched as:** PresentCompleteModeCopy · page flip · composite manager
