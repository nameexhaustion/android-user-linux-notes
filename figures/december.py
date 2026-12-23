"""Figures for visual faults recorded in December, in android/ and devices/. Run: python3 figures/december.py"""
from figlib import *

W, H = 210, 118  # a 16:9 frame of a strip


def blur(body, sd):
    """Soften body. The filter region is widened so that edges aren't cut off."""
    i = uid()
    return (f'<filter id="{i}" x="-20%" y="-20%" width="140%" height="140%"><feGaussianBlur stdDeviation="{sd:g}"/></filter>'
            f'<g filter="url(#{i})">{body}</g>')


def fade(body, opacity):
    return f'<g opacity="{opacity:g}">{body}</g>'


def ring(x, y, r):
    """Points at the fault."""
    return circle(x, y, r, "none", TONE["bad"][2], 4)


def taskbar(w, h, y, icon, fill="#EEF2F8"):
    n, gap = 5, icon * .7
    x0 = (w - n * icon - (n - 1) * gap) / 2
    colours = (PRIMARY, "#E8710A", "#146C2E", "#A142F4", "#5F6368")
    return rect(0, y, w, h, fill) + "".join(
        rect(x0 + i * (icon + gap), y + (h - icon) / 2, icon, icon, c, icon * .28) for i, c in enumerate(colours))


# ---- Samsung DeX: a window darkens when it is maximized or restored. Sizes: 1213 x 809 and 1920 x 1024 on 1920 x 1080.

SMALL, LARGE = (39, 13, 133, 88), (0, 0, W, 112)


def dex(size, state):
    """state: page, dark (black at part opacity over the old window's blur), rising, black."""
    x, y, w, h = size

    def page(a, b, c, d):
        body = landscape(c * .44, d * .5) + at(c * .44 + 8, 4, lines(0, 0, [c * .4, c * .32, c * .38, c * .26], 10, 5))
        return at(a, b, rect(0, 0, c, d, SURFACE, 5) + clip(0, 0, c, d, rect(0, 0, c, 13, "#DDE3EA") + at(8, 21, body), 5)
                  + rect(0, 0, c, d, "none", 5, "#8A9099", 1))
    s = landscape(W, H, "mint") + taskbar(W, 6, 112, 4)
    if state == "page":
        return s + page(*size)
    if state == "black":
        return s + rect(x, y, w, h, "#17181A", 5)
    s += clip(0, 0, W, 112, blur(page(*SMALL), 5)) + rect(x, y, w, h, "#000", 5, extra='opacity=".62"')
    return s + (fade(page(*size), .5) if state == "rising" else "")


save("devices/samsung/assets/dex-maximize-darkens.svg", strip(
    [(dex(SMALL, "page"), None, "Small window"), (dex(LARGE, "dark"), "bad", "Dark"),
     (dex(LARGE, "rising"), "bad", "Fading in"), (dex(LARGE, "page"), None, "Large window"),
     (dex(LARGE, "page"), None, "Large window"), (dex(SMALL, "page"), None, "DeX's picture"),
     (dex(SMALL, "black"), "bad", "Nearly black"), (dex(SMALL, "page"), None, "Small window"),
     (dex(LARGE, "page"), "good", "Large window")] + [(dex(SMALL, "page"), "good", "Small window") for _ in range(3)],
    W, H, 4,
    "Twelve numbered frames of a DeX window. While it is maximized, frame 2 is dark grey and in frame 3 the page fades in. While it is "
    "restored without the fix, frame 7 is nearly black. With the fix, frames 10 to 12 show the page throughout.",
    [("Maximize, not solved", "bad", 0), ("Restore, before the fix", "bad", 4), ("Restore, with the fix", "good", 8)]))


# ---- The previous app shows between a closing panel and the chosen window

def app(kind):
    if kind == "old":
        return (rect(0, 0, W, H, "#FFF3E0") + rect(0, 0, W, 24, "#E8710A") + text(10, 17, "Mail", 14, "#fff", 600)
                + "".join(circle(18, 40 + i * 25, 7, "#F3B27A") + lines(34, 34 + i * 25, [150, 96], 9, 5, "#C9A98A") for i in range(3)))
    return at(0, 24, landscape(W, H - 24)) + rect(0, 0, W, 24, PRIMARY) + text(10, 17, "Map", 14, "#fff", 600)


def panel(tap=False):
    s = rect(0, 0, W, H, "#E9EEF6") + text(W / 2, 22, "Open windows", 14, INK, 500, "middle")
    for x, k in ((16, "old"), (110, "new")):
        s += at(x, 36, clip(0, 0, 84, 47.2, at(0, 0, app(k), .4), 6)) + rect(x, 36, 84, 47.2, "none", 6, "#8A9099", 1.5)
    return s + lines(62, 96, [86], h=8) + (circle(156, 64, 13, PRIMARY_BOX, PRIMARY, 2) + cursor(155, 62, .9) if tap else "")


save("android/windows-and-input/assets/panel-close-flashes-previous-app.svg", strip(
    [(panel(True), None, "Map is chosen"), (app("old"), "bad", "Mail flashes"), (app("old"), "bad", "Mail flashes"), (app("new"), None, "Map")]
    + [(panel(True), None, "Map is chosen"), (panel(), "good", "Panel stays"), (app("new") + fade(panel(), .45), "good", "Map arrives"), (app("new"), "good", "Map")],
    W, H, 4,
    "Eight numbered frames. In a panel of open windows the map is chosen while mail is the app behind. Closed at once, frames 2 and 3 show mail "
    "before the map appears. When the panel waits, it stays until the map arrives, and mail never shows.",
    [("Panel closes at once", "bad", 0), ("Panel waits", "good", 4)]))


# ---- ZUI Desk: the bars stay over a black overlay. The screen is 3840 x 2560, the taskbar 150 high.

def zui(bars):
    w = PW - 14
    h = w * 2560 / 3840
    s = rect(0, 0, w, h, "#000")
    if bars:
        t = w * 150 / 3840
        s += text(12, 17, "10:24", 14, "#fff", 500)
        s += path(f"M{w-64:g} 16l8 -9l8 9Z", "#fff") + rect(w - 36, 7, 20, 10, "none", 2.5, "#fff", 1.6) + rect(w - 34, 9, 12, 6, "#fff", 1)
        s += taskbar(w, t, h - t, 12)
    return rect(0, 0, PW, h + 14, "#5F6368", 18) + at(7, 7, clip(0, 0, w, h, s, 12))


save("devices/lenovo/assets/zui-desk-bars-over-overlay.svg", pair(
    zui(True), zui(False), 304, "Overlay in Desk mode", "Intended",
    "Two tablet screens that should be wholly black. In Desk mode the clock, the status icons and the taskbar stay visible. The other is black from edge to edge."))


# ---- An empty window under a translucent panel. Window (441,120) to (1479,822) on 1920 x 1080.

def desk(empty):
    k = PW / 1920
    h = 1080 * k
    s = landscape(PW, h, "mint")
    if empty:
        s += at(441 * k, 120 * k, window(1038 * k, 702 * k, "", barh=22, r=9, bg="#FAFAFA"))
    s += rect(24, 146, PW - 48, 92, "#E9EEF6", 18, "#FFFFFF", 1.5, 'fill-opacity=".86"')
    for i, hue in enumerate(("day", "dusk", "grey", "day")):
        s += at(42 + i * 94, 162, clip(0, 0, 82, 46, landscape(82, 46, hue), 8)) + rect(42 + i * 94, 216, 56, 7, "#8A9099", 3.5)
    return clip(0, 0, PW, h, s, 12) + rect(0, 0, PW, h, "none", 12, "#5F6368", 3)


save("android/windows-and-input/assets/empty-window-under-panel.svg", pair(
    desk(True), desk(False), 252, "Panel from an activity", "Panel without one",
    "A desktop with a translucent panel along the bottom. On the left an empty white window with a title bar lies under the panel. On the right there is only the panel."))


# ---- MagicOS refuses Maximize: Chrome draws 869 x 573 in a window of 887 x 591

def refused(ok):
    k = PW / 887
    h = 591 * k
    w2, h2 = (PW, h) if ok else (869 * k, 573 * k)
    page = at(20, 18, landscape(190, 110)) + lines(230, 26, [180, 150, 172, 120], 24, 10) + lines(20, 148, [390, 350, 372], 22, 10)
    b = rect(0, 0, w2, h2, SURFACE) + rect(0, 0, w2, 72, "#DDE3EA") + rect(12, 7, 170, 32, SURFACE, 10) + text(26, 28, "Example page", 14, INK, 500)
    b += rect(0, 34, w2, 38, SURFACE) + path("M26 46l-7 7l7 7M19 53h14", stroke=QUIET, sw=2) + rect(48, 41, w2 - 64, 24, "#EDF1F7", 12)
    b += path(f"M{w2-26:g} 13l10 10m0 -10l-10 10", stroke=INK, sw=1.8) + rect(w2 - 56, 13, 10, 10, "none", 2, INK, 1.8)
    return rect(0, 0, PW, h, "#000") + clip(0, 0, w2, h2, b + at(0, 72, page)) + rect(0, 0, PW, h, "none", 0, OUTLINE)


save("devices/honor/assets/refused-maximize-black-strips.svg", pair(
    refused(False), refused(True), 299, "Same size sent again", "Size left to Chrome",
    "Two browser windows of the same size after Maximize was refused. On the left the browser is drawn slightly too small, with a black strip along "
    "the right and the bottom edge. On the right it fills the window."))


# ---- "OBJ" in a dotted box

def status(ok):
    flame = path("M10 0C12 6 18 8 18 15A8.5 8.5 0 0 1 1 15C1 11 4 10 4 6C7 7 8 4 10 0Z", "#B3540E")
    s = rect(0, 0, PW, 150, SURFACE, 18, OUTLINE) + text(24, 44, "Temperature", 22, INK, 600)
    s += at(24, 82, flame) + text(52, 102, "Moderate", 22, INK)
    s += rect(162, 78, 116, 34, "#FEF3C7", 17) + text(220, 102, "Surface", 22, "#7A5200", 500, "middle")
    s += at(294, 82, flame) + text(320, 102, "Chip", 22, INK)
    if ok:
        return s + text(367, 102, "…", 22, INK)
    return s + rect(376, 80, 44, 30, "none", 2, INK, 1.8, 'stroke-dasharray="3 3"') + text(398, 101, "OBJ", 16, INK, 500, "middle")


save("android/windows-and-input/assets/obj-box-in-ellipsized-text.svg", pair(
    status(False), status(True), 150, "Cut by Android", "Cut by the app",
    "The same one-line status with small icons and a highlighted word, too long for its space. On the left it ends in a dotted box with the letters OBJ. On the right it ends in three dots."))


# ---- A title cut to the width of the spinner above it. Three units are 1 dp: spinner 32 dp, gap 12 dp, text 16 sp.

def connecting(ok):
    cx = PW / 2
    s = rect(0, 0, PW, 250, SURFACE, 18, OUTLINE)
    s += circle(cx, 82, 43, "none", PRIMARY_BOX, 9) + path(f"M{cx:g} 39A43 43 0 0 1 {cx+43:g} 82", stroke=PRIMARY, sw=9)
    s += text(cx, 212, "Connecting…" if ok else "Con", 48, INK, 600, "middle")
    if not ok:
        s += rect(cx - 48, 34, 96, 192, "none", 0, TONE["bad"][2], 2.5, 'stroke-dasharray="8 7"')
    return s


save("android/windows-and-input/assets/title-cut-to-spinner-width.svg", pair(
    connecting(False), connecting(True), 250, "As wide as the spinner", "As wide as the text",
    "A spinner with a title below it. On the left a dashed outline as wide as the spinner holds only the letters Con. On the right the title reads Connecting."))


# ---- A mouse pointer left on the tablet

def screens(left):
    s = rect(0, 0, 250, 150, "#3C4043", 10) + at(6, 6, clip(0, 0, 238, 138, landscape(238, 138, "mint"), 6))
    s += rect(112, 150, 26, 22, "#5F6368") + rect(76, 170, 98, 9, "#5F6368", 4)
    s += rect(212, 100, 236, 158, CARD, 18) + rect(218, 106, 230, 152, "#3C4043", 16) + at(225, 113, clip(0, 0, 216, 138, landscape(216, 138) + taskbar(216, 20, 118, 12), 10))
    return s + (cursor(322, 160, 1.3) + ring(334, 176, 32) if left else "")


save("devices/honor/assets/leftover-mouse-pointer.svg", pair(
    screens(True), screens(False), 258, "After the mouse is gone", "Expected",
    "A monitor and a tablet with no mouse connected. On the left a mouse pointer is still shown on the tablet, marked with a red ring. On the right there is none."))
