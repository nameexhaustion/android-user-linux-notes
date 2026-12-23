---
devices: [TB522FU, TB710FU]
component: X11 scale settings under Xwayland (GTK, Electron, Parsec)
status: workaround-tested
---

# X11 apps are oversized on a tablet or after moving to a monitor

▤ Lenovo TB522FU · Android 16 · with an HDMI monitor<br>
▤ Lenovo TB710FU · Android 16

- **Symptom:** the menus, text and controls of an X11 app such as ChatGPT or Parsec are far too large,
  either everywhere or only on a monitor of lower density.
- **Cause:** one of three, told apart below. `GDK_SCALE` makes the app scale twice, GTK stops hearing
  about changes, or the app starts with the tablet's density.
- **Fix:** in the window manager: publish the scale through XSETTINGS and `Xft.dpi`, never through
  `GDK_SCALE`, and own the settings with a separate window.
  - **Workarounds for users:** remove `GDK_SCALE` from the app's environment, restart the app on the monitor, or
    resize its window.

| When it is oversized | Cause | What helps |
|---|---|---|
| Always, on every screen | [`GDK_SCALE` is set](#gdk_scale-makes-electron-scale-twice) | Unset it |
| After a move from the tablet to a monitor | [GTK no longer hears about changes](#gtk-stops-following-changes) | Start the app again on the monitor |
| At launch on a monitor, until you resize | [The app starts with the wrong density](#parsec-opens-with-the-wrong-density) | Resize the window |

## What to do

- **In a window manager or compositor:** publish the scale through XSETTINGS and `Xft.dpi`, never
  through `GDK_SCALE`, and own the XSETTINGS selection with a window used for nothing else.
- **Electron or GTK 3 apps:** start them with `env -u GDK_SCALE`. Java's desktop programs may rely on
  that variable, so give them `J2D_UISCALE` instead.
- **An app that stayed large after a move:** quit it fully and start it on the monitor.
- **Parsec:** resize its window once.

## How to check

1. In the app's environment, look for `GDK_SCALE`:
   `tr '\0' '\n' < /proc/<pid>/environ | grep GDK`.
2. Read the X font setting on each screen with `xrdb -query | grep Xft.dpi`. If it changes when the
   window moves and the app doesn't, GTK has probably stopped listening.
3. Ask X for the owner of the `_XSETTINGS_S0` selection and compare it with the window in
   `_NET_SUPPORTING_WM_CHECK`. If they are the same window, the second cause applies.
4. For a launch problem, note `Xft.dpi` and the monitor size from `xrandr` before the first resize, and
   again after a change of focus.

## `GDK_SCALE` makes Electron scale twice

On X11, Chromium takes its scale from GTK 3: the monitor scale times the font resolution divided by 96.
With `GDK_SCALE` set, GTK treats the monitor scale as fixed and ignores the unscaled font setting
`Gdk/UnscaledDPI`. It then reads `Xft/DPI`, which already includes the scale.

| At a scale of 2.5, with `GDK_SCALE=3` | Font resolution | Result |
|---|---:|---|
| `GDK_SCALE` set | 240 | 3 × 240 ÷ 96 = 7.5 |
| Not set | 80 | 3 × 80 ÷ 96 = 2.5 |

![The same chat window twice. With GDK_SCALE set, the menu and one or two messages fill it. Without it, everything is a third of that size and a whole conversation fits.](assets/x11-gdk-scale-twice.svg)

*Illustration. The two scales and the window's width are the recorded ones; the app is invented.*

The ChatGPT app then fitted only about 430 CSS pixels into a window 3,438 pixels wide. The
resolution of 240 is the published 288 times `GDK_DPI_SCALE`, which was 0.833.

Setting `Xft/DPI` to 96 instead fixes GTK and Chromium but breaks Qt 6, which reads the same value. A Qt
test fell from scale 3 to 1.

## GTK stops following changes

GTK watches one X window for scale changes, the owner of the XSETTINGS selection. When an app asks for
the window manager's name, GTK 3.24.52 also subscribes to the window manager's identity window with
fewer events. If both are the same window, the second subscription replaces the first, and later changes
go unheard. The two places are GTK's
[settings client](https://github.com/GNOME/gtk/blob/gtk-3-24/gdk/x11/xsettings-client.c#L491-L527) and its
[window manager lookup](https://github.com/GNOME/gtk/blob/gtk-3-24/gdk/x11/gdkscreen-x11.c#L1427-L1476).

In the affected ChatGPT window, the X scale went from 3 to 1 and `Xft.dpi` from 288 to 96, but its
File label barely changed: 61 × 32 pixels on the tablet, 59 × 30 on the monitor. A second, signed-out copy of the app on the same X server shrank as
it should. After xp gave XSETTINGS a window of its own, a GTK app followed a trip to the monitor and
back, from 3 to 1 to 3.

**Two screens at once still disagree.** X has one scale for all its windows. If the window manager takes
it from the focused window, an app on the monitor grows when an X11 window on the tablet gets focus, and
shrinks when it gets focus itself.

## Parsec opens with the wrong density

After x86 Parsec was closed on the tablet's screen and opened again on the monitor, its controls stayed
large until the first resize. Xwayland was already running.

![Two Parsec windows of the same size. At launch the text and buttons are so large that they run past the edge. After a resize they fit.](assets/parsec-oversized-at-monitor-launch.svg)

*Illustration. The sizes are invented.*

Xwayland reports density in more than one place, and they can disagree. In another session the font
setting said 96 dpi while the X screen still reported 240 by 241. A running Xwayland can update the
monitor size it reports through RandR, but its core screen keeps the density it started with. Which value
Parsec reads is unknown.

xp now starts Xwayland with the density of the window being opened when it knows it, and updates RandR and
the font settings together for the focused window. When no X window is left, it takes the density of the
next launch.

## Tested on

- ▤ TB710FU: `GDK_SCALE` with the ChatGPT desktop app and a small GTK 3 program. Visual Studio Code on X11
  had its normal size without the variable. GTK 4 was not checked.
- ▤ TB522FU: ChatGPT and Parsec, between the built-in screen and HDMI.
- The XSETTINGS fix was confirmed with a GTK program, not with the ChatGPT window that had failed.
  Starting ChatGPT again is advice drawn from the second copy, which followed the scale.
- The density changes for Parsec were tested only on a computer, through the font settings that result.
  Parsec's first size on the monitor is not verified, and a program that reads RandR very early may still
  see the old value.
