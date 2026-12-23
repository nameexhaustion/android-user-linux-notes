"""Figures for the Honor quirk pages and the screen-size page. Run: python3 figures/honor.py"""
from figlib import *

OUT = "devices/honor/assets/"


# ---- 10-bit windows: regions cleared with alpha 0 are black

def blender(ok):
    w, h = PW, 290
    ih = h - 36
    pane = lambda c: c if ok else "#000000"
    s = rect(0, 0, w, ih, "#B9C0CA")
    s += rect(0, 0, w, 26, "#E4E8EE") + "".join(text(14 + i * 62, 18, t, 14, INK) for i, t in enumerate(("File", "Edit", "View", "Help")))
    s += rect(6, 32, 296, 160, pane("#DDE2E9"), 6) + rect(308, 32, w - 314, 160, pane("#EEF1F5"), 6) + rect(6, 198, w - 12, 50, pane("#EEF1F5"), 6)
    if ok:
        for i in range(7):
            s += path(f"M{30+i*40} 180L{100+i*18} 96", stroke="#B3BBC6", sw=1.2)
        for y in (108, 126, 150, 176):
            s += path(f"M10 {y}H298", stroke="#B3BBC6", sw=1.2)
        s += path("M118 92l38 -16l38 16l-38 16z", "#F4F6F9") + path("M118 92l38 16v46l-38 -18z", "#8D97A5") + path("M194 92l-38 16v46l38 -18z", "#BCC4CF")
        s += lines(320, 46, [96, 70, 104, 60, 88], 26, 10)
        s += path("M20 224H428", stroke="#9AA3AF", sw=2) + "".join(path(f"M{40+i*46} 216v16", stroke="#9AA3AF", sw=2) for i in range(9))
        s += rect(130, 206, 4, 36, PRIMARY)
    return window(w, h, s, "Blender")


save(OUT + "ten-bit-window-black.svg", pair(
    blender(False), blender(True), 290, "10-bit window", "8-bit window",
    "Two Blender windows. With a 10-bit window the viewport, the side panel and the timeline are black. With an 8-bit window all three are drawn."))


# ---- A dialog drawn at the monitor's density in a window that MagicOS shrinks

def monitor(k):
    """k: how large the dialog's contents are, 1 for the right size."""
    w, h = PW, 262
    dw, dh = 210, 146
    def picker():
        s = rect(0, 0, dw, dh, SURFACE)
        n = 4 if k == 1 else 9
        s += text(12, 22, "Open file", 16, INK, 500) if k == 1 else rect(5, 5, 26, 4, INK, 2)
        for i in range(n):
            y = (36 + i * 21) * (1 if k == 1 else .42)
            f = 1 if k == 1 else .42
            s += rect(12 * f, y, 16 * f, 13 * f, "#F2B84B", 2 * f) + rect(36 * f, y + 2 * f, (120 - i * 9) * f, 9 * f, "#9AA3AF", 4 * f)
        bw, bh = (62, 24) if k == 1 else (26, 10)
        s += rect(dw - bw - 8 * k, dh - bh - 8 * k, bw, bh, PRIMARY, bh / 2)
        if k == 1:
            s += text(dw - 8 - bw / 2, dh - 15, "Open", 14, "#fff", 500, "middle")
        return clip(0, 0, dw, dh, s, 8) + rect(0, 0, dw, dh, "none", 8, "#5F6368", 1.8)
    screen = landscape(w - 16, 216, "mint") + at(18, 16, window(230, 178, lines(14, 16, [190, 150, 176, 120, 160], 24, 10), "Notes"))
    screen += at(196, 54, picker())
    return (rect(0, 0, w, 232, "#3C4043", 14) + at(8, 8, clip(0, 0, w - 16, 216, screen, 8))
            + rect(w / 2 - 22, 232, 44, 16, "#5F6368") + rect(w / 2 - 74, 246, 148, 10, "#5F6368", 5))


save(OUT + "tiny-dialog-on-monitor.svg", pair(
    monitor(.42), monitor(1), 262, "Tiny contents", "Right size",
    "A monitor with a file dialog over a normal window. On the left the dialog's list and button are less than half the size they should be and fill only a corner of it. On the right they match the window behind."))


# ---- A camera preview turned by the wrong screen's rotation

def preview(turned):
    w, h = PW, 290
    vw, vh = 400, 225
    def person(pw, ph):
        cx, r = pw / 2, min(pw, ph) * .17
        return (rect(0, 0, pw, ph, "#CFE3F7") + rect(pw * .08, ph * .1, pw * .16, ph * .34, "#FFFFFF", 4, "#8FB2D3")
                + path(f"M{cx-r*2.3:g} {ph:g}V{ph*.4+r*2.6:g}Q{cx-r*2.3:g} {ph*.4+r*1.1:g} {cx:g} {ph*.4+r*1.1:g}Q{cx+r*2.3:g} {ph*.4+r*1.1:g} {cx+r*2.3:g} {ph*.4+r*2.6:g}V{ph:g}z", "#3E7CB8")
                + circle(cx, ph * .4, r, "#F0C39E") + path(f"M{cx-r:g} {ph*.4:g}a{r:g} {r:g} 0 0 1 {2*r:g} 0c{-r*.6:g} {-r*.5:g} {-r*1.4:g} {-r*.5:g} {-2*r:g} 0z", "#5B4033")
                + circle(cx - r * .35, ph * .41, 3, INK) + circle(cx + r * .35, ph * .41, 3, INK) + path(f"M{cx-r*.35:g} {ph*.4+r*.5:g}q{r*.35:g} {r*.3:g} {r*.7:g} 0", stroke=INK, sw=2))
    pic = person(vw, vh) if not turned else f'<g transform="translate({vw} 0) rotate(90)">{person(vh, vw)}</g>'
    return window(w, h, rect(0, 0, w, h, "#EDF1F7") + at(24, 14, clip(0, 0, vw, vh, pic, 12)), "Video call")


save("android/display-and-capture/assets/camera-preview-quarter-turn.svg", pair(
    preview(True), preview(False), 290, "Wrong rotation", "Expected",
    "Two video call windows with a self-view. On the left the person lies on their side, a quarter turn out. On the right the person is upright."))
