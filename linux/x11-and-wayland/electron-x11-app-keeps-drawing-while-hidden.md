---
devices: [YLE-W09, CPH2343]
component: Wayland compositors that run Electron or Chromium X11 apps through Xwayland
status: timing-tested
---

# An Electron app under Xwayland keeps using the CPU while its window is hidden

▤ Honor YLE-W09 · Android 17 (MagicOS 11)<br>
📱 OPPO CPH2343

- **Symptom:** the app goes on using CPU and GPU after its window is out of sight. On the YLE-W09, ChatGPT with live
  sessions used 83.5% of a core while visible and still 47.8% while hidden, Xwayland included.
- **Cause:** not established. ChatGPT's window had nothing that marked it as hidden, so the app may go on drawing. With
  live sessions, some of the CPU time may be real work.
- **Fix:** in the compositor: while none of Xwayland's windows are shown, report a lower refresh rate to Xwayland
  (about 15 Hz as the RandR output rate), and restore it before showing one.
  - **Workarounds for users:** start the app on Wayland with `--ozone-platform=wayland`. Only one comparison
    supports this.

## What to do

Lower the rate to about 15 Hz, not further. In one test, 15 Hz cut the page's animation callbacks from about 45 to 14
per second, but 1 Hz only to 25. The rate doesn't help every window: with another window type (X11 visual) in the same
test, the page ran about 5 callbacks per second at any rate.

Setting `_NET_WM_STATE_HIDDEN` gave no proven saving: in one cycle the total went from 58.2% to 53.9% of a core,
then to 63.9% after removal. That state can also
[freeze the window](x11-electron-window-frozen-net-wm-state-hidden.md).

## How to check

Hide the window and compare the app's CPU time with the time while it was visible. Count the page's animation
callbacks too, if you can: they show whether the app still draws at the full rate.

## Details

A copy of ChatGPT's Electron scrolled a local page on the YLE-W09, under a test compositor with no screen. Runs
alternated normal, lowered, lowered, normal, 7 seconds each. The page counted as visible throughout.

| Output rate | Animation callbacks per second | Electron's CPU, % of a core |
|---|---:|---:|
| Normal, 59.86 Hz | 59.86 | 64.00 |
| Lowered, 14.69 Hz | 14.71 | 26.93 (57.9% less) |

Xwayland's and the compositor's own CPU aren't included.

On the CPH2343, the rate Xwayland saw went from 59.92 to 14.99 Hz on Home and back to 59.92 Hz on return, in each of
3 cycles. Content was on screen again afterwards.

**How much a hidden window costs depends on the app.** A scrolling test page in the same Electron, with its background
throttling switched off, slowed down by itself when hidden under Xwayland: from 118 to about 5 frames submitted per
second, and from 58.7% to 9.9% of a core. On native Wayland it used 1.2% while hidden.

## Tested on

- ▤ YLE-W09, 28 December 2026. The CPU figures while hidden with live sessions come from a single switch of 70 seconds.
- 📱 CPH2343, 28 December 2026: only that the rate drops and recovers.
- Not measured: the CPU this saves for an app hidden on a real device, battery, GPU savings, and the time to the first
  repaint on return.

**Also searched as:** background CPU · occluded window · battery drain
