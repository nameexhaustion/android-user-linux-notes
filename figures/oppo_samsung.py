"""Figures for the OPPO and Samsung pages."""
from figlib import *

# ---- DeX moves a raised window. Rectangles measured on a 1920 x 1080 monitor.

ASKED, GOT = (186, 52, 1459, 901), (882, 322, 1920, 1024)


def desk(box, ghost=None):
    k = PW / 1920
    h = 1080 * k
    s = landscape(PW, h, "mint")
    if ghost:
        a, b, c, d = (v * k for v in ghost)
        s += rect(a, b, c - a, d - b, "#FFFFFF", 9, INK, 2, 'fill-opacity=".35" stroke-dasharray="7 5"')
    a, b, c, d = (v * k for v in box)
    w, hh = c - a, d - b
    page = at(14, 14, landscape(w * .42, 62, "dusk")) + lines(w * .42 + 28, 18, [w * .42, w * .34, w * .38], 20, 8)
    page += lines(14, 94, [w * .86, w * .74, w * .8], 18, 8)
    s += at(a, b, window(w, hh, page, barh=22, r=9))
    s += rect(0, h - 13, PW, 13, "#E9EEF6")
    return clip(0, 0, PW, h, s, 12) + rect(0, 0, PW, h, "none", 12, "#5F6368", 3)


save("android/windows-and-input/assets/dex-raised-window-jumps.svg", pair(
    desk(GOT, ASKED), desk(ASKED), 252, "Raised from a shortcut", "Position asked for",
    "A desktop with one window. The app asked for a place at the top left, shown dashed. The window landed at the bottom right."))
