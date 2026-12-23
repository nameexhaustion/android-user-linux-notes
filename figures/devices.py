"""Figures for the pages under devices/ and hardware/. Run: python3 figures/devices.py"""
from figlib import *

BACK = "#EEEDF4"  # the colour ZUI put behind the floating terminal, measured


def blur(body, dev):
    i = uid()
    return (f'<filter id="{i}" x="-20%" y="-20%" width="140%" height="140%"><feGaussianBlur stdDeviation="{dev:g}"/></filter>'
            f'<g filter="url(#{i})">{body}</g>')


def wallpaper(w, h, streaks=True):
    """A landscape with fine streaks, so that sharp and blurred can be told apart."""
    s = ""
    if streaks:
        s = "".join(path(f"M{x:g} 0l{-h*.35:g} {h:g}", stroke="#FFFFFF", sw=3, extra='opacity=".6"') for x in range(10, int(w + h * .35), 22))
    return clip(0, 0, w, h, landscape(w, h) + s)


def device(w, h, body):
    """A tablet's screen: body is drawn in the box w by h, inside a dark edge."""
    return rect(0, 0, w, h, "#3C4043", 18) + clip(7, 7, w - 14, h - 14, body, 12)


def glass(w, h, behind, tint=.42):
    """A translucent terminal. behind is what shows through it, in the box w by h."""
    size, bar = 17, 34
    ls = [("$ ls", INK), ("Documents  Music", "#0B3D91"), ("$ _", INK)]
    t = "".join(text(size * .9, bar + size * (1.7 + i * 1.6), a, size, c, 500, mono=True) for i, (a, c) in enumerate(ls))
    inner = (behind + rect(0, 0, w, h, "#FFFFFF", extra=f'opacity="{tint}"') + rect(0, 0, w, bar, "#DDE3EA")
             + text(14, bar / 2 + 5, "Terminal", 15, INK, 500) + path(f"M{w-bar*.7:g} {bar*.35:g}l{bar*.3:g} {bar*.3:g}m0 {-bar*.3:g}l{-bar*.3:g} {bar*.3:g}", stroke=INK, sw=1.8) + t)
    return clip(0, 0, w, h, inner, 12) + rect(0, 0, w, h, "none", 12, "#8A9099")


def through(x, y, body):
    """The part of a full-screen body that lies behind something placed at x, y."""
    return at(-x, -y, body)


# ---- A window missing from the mirror while it is resized

def resizing(panel):
    w, h = PW, 290
    page = landscape(300, 118) + lines(14, 134, [230, 180], 18)
    s = rect(0, 0, w, h, "#D6E4F0") + at(24, 24, browser(300, 236, page, "Map"))
    if not panel:
        s += rect(196, 92, 214, 168, "none", 16, TONE["bad"][2], 3, 'stroke-dasharray="9 8"')
    else:
        s += rect(196, 92, 214, 168, "#F4F6FA", 16, "#8A9099", 2)
        s += rect(273, 146, 60, 60, PRIMARY, 16) + path("M290 166h26M290 176h26M290 186h16", stroke="#fff", sw=4)
        s += path("M420 252v18h-18", stroke=PRIMARY, sw=5) + cursor(412, 258)
    return device(w, h, s)


save("devices/honor/assets/resize.svg", pair(
    resizing(False), resizing(True), 290, "Mirror: window missing", "Tablet: resize panel",
    "The same moment on two screens. The mirror shows only the browser behind. The tablet also shows a plain panel with the app's icon where the window is being resized."))


# ---- Tinted first frames

def swatches(green):
    w, h = PW, 230
    body = "".join(rect(24 + i * 206, 24, 194, 104, c, 14, OUTLINE) for i, c in enumerate(("#FDFDFD", green)))
    return window(w, h, body + lines(24, 148, [400, 300], 20), "Remote screen")


save("devices/honor/assets/remote-start-green.svg", pair(
    swatches("#4BFE0D"), swatches("#00FC00"), 230, "First frame", "After 141 ms",
    "A remote screen with a white and a green patch. In the first frame the green is yellowish, 4BFE0D. Once settled it is pure green, 00FC00. White is the same in both."))


# ---- Blur that flashes in Mirror mode

FW, FH = 236, 150


def typing(n, wrong):
    x, y, w, h = 34, 28, 168, 94
    if wrong:  # the wallpaper's corner, enlarged
        behind = blur(at(-250, -190, landscape(FW * 2, FH * 2, "dusk")), 5)
    else:
        behind = blur(through(x, y, landscape(FW, FH, "dusk")), 7)
    g = clip(0, 0, w, h, behind + rect(0, 0, w, h, "#FFFFFF", extra='opacity=".3"') + rect(0, 0, w, 22, "#DDE3EA")
             + text(12, 52, "$ " + "make all"[:n * 2], 17, INK, 500, mono=True) + rect(14 + 10.2 * (n * 2 + 2), 38, 9, 18, INK), 10)
    return landscape(FW, FH, "dusk") + at(x, y, g + rect(0, 0, w, h, "none", 10, "#5F6368"))


bad = [(typing(i + 1, i in (1, 2)), "bad" if i in (1, 2) else None, "Wrong blur" if i in (1, 2) else "Normal blur") for i in range(4)]
good = [(typing(i + 1, False), "good", "Normal blur") for i in range(4)]
save("devices/honor/assets/glass-blur-flash.svg", strip(
    bad + good, FW, FH, 4,
    "Eight frames of typing into a translucent terminal. With a mirrored monitor, the blurred background jumps to another part of the wallpaper in frames 2 and 3. Without one it stays the same.",
    [("Monitor mirrors the tablet", "bad", 0), ("No monitor", "good", 4)]))


# ---- Old content while maximizing

def calculator(w, h):
    k = h / 150
    s = rect(0, 0, w, h, "#FAFBFD") + rect(0, 0, w, 20 * k, "#DDE3EA") + text(w - 10 * k, 46 * k, "42", 22 * k, INK, 500, "end")
    cw, ch = (w - 10 * k) / 4, (h - 58 * k) / 4
    for r in range(4):
        for c in range(4):
            s += rect(5 * k + c * cw + 1.5, 56 * k + r * ch + 1.5, cw - 3, ch - 3, PRIMARY_BOX if c == 3 else "#E9EEF6", 5 * k)
    return s


def desk():
    return landscape(FW, FH, "mint")


small = lambda: desk() + at(50, 24, clip(0, 0, 128, 96, calculator(128, 96), 8) + rect(0, 0, 128, 96, "none", 8, "#5F6368"))
snap = lambda: desk() + at(22, 10, clip(0, 0, 194, 130, at(0, 0, calculator(128, 96), 194 / 128, 130 / 96), 8) + rect(0, 0, 194, 130, "none", 8, "#5F6368"))
gap = lambda: rect(0, 0, FW, FH, "#000000") + clip(0, 0, 128, 96, calculator(128, 96))
full = lambda: calculator(FW, FH)
save("devices/lenovo/assets/maximize.svg", strip(
    [(small(), None, "Small window"), (snap(), None, "Growing"), (gap(), "bad", "Black, old size"), (full(), None, "Full size"),
     (small(), "good", "Small window"), (snap(), "good", "Growing"), (snap(), "good", "Snapshot stays"), (full(), "good", "Full size")], FW, FH, 4,
    "Eight frames of a calculator being maximized. When the app reports too early, frame 3 is black with the old small picture in the top left corner. When it waits, the snapshot stays until the full-size picture is ready.",
    [("Reported at once", "bad", 0), ("Reported when ready", "good", 4)]))


# ---- Blur that isn't drawn, and the grey behind a floating window

def over_wallpaper(blurred):
    b = wallpaper(PW, 260)
    return glass(PW, 260, blur(b, 11) if blurred else b)


save("devices/lenovo/assets/zui-window-blur-device-control.svg", pair(
    over_wallpaper(False), over_wallpaper(True), 260, "Blur not drawn", "Blur drawn",
    "A maximized translucent terminal over a striped wallpaper. On the left the stripes stay sharp behind the text. On the right they are blurred."))


def floating():
    w, h = PW, 260
    return clip(0, 0, w, h, wallpaper(w, h) + at(70, 44, glass(w - 140, h - 88, rect(0, 0, w, h, BACK), 0)), 16)


def maximized():
    w, h = PW, 260
    return clip(0, 0, w, h, glass(w, h, wallpaper(w, h)), 16)


save("devices/lenovo/assets/terminal-glass-tb710fu.svg", pair(
    floating(), maximized(), 260, "Floating: flat grey", "Maximized: see-through",
    "The same translucent terminal twice. Floating, it shows a flat light grey. Maximized, the wallpaper shows through.", ("bad", "note")))


# ---- Taps that pass through

def tap(hit):
    w, h = PW, 290
    s = rect(0, 0, w, h, SURFACE) + rect(0, 0, w, 44, PANEL) + text(18, 29, "App behind", 17, INK, 500)
    for i in range(5):
        on = i == 3 and not hit
        y = 48 + i * 48
        s += rect(4, y, w - 8, 46, "#F9DEDC" if on else SURFACE, 8, TONE["bad"][2] if on else None, 2.5)
        s += circle(30, y + 23, 12, TONE["bad"][2] if on else "#C7CDD6") + rect(w - 74, y + 18, 56, 10, TONE["bad"][2] if on else "#C7CDD6", 5)
    ok = TONE["good"][2]
    body = lines(18, 22, [190, 150], 22) + rect(18, 90, 204, 50, ok if hit else PRIMARY_BOX, 25) + text(120, 121, "Button", 17, "#fff" if hit else ON_PRIMARY_BOX, 500, "middle")
    s += at(104, 60, window(240, 196, body, "Floating window"))
    s += circle(280, 214, 24, INK if hit else TONE["bad"][2]).replace("/>", ' opacity=".35"/>') + circle(280, 214, 11, "#fff", INK if hit else TONE["bad"][2], 4)
    return clip(0, 0, w, h, s, 16) + rect(0, 0, w, h, "none", 16, OUTLINE)


save("devices/samsung/assets/samsung-tap-pass-through.svg", pair(
    tap(False), tap(True), 290, "Tap goes to the app behind", "Tap reaches the window",
    "A finger taps a button in a floating window. On the left, a list row of the app behind it is selected instead. On the right, the button reacts."))


# ---- The monitor stays off after the tablet cools

def dropout():
    w, h, x0, s = 928, 400, 190, 14.0  # s: pixels per second
    X = lambda t: x0 + 92 + t * s
    Y = lambda c: 60 + (48.6 - c) * 42
    bad, ok = TONE["bad"], TONE["good"]
    end = w - PAD
    b = text(PAD, Y(48) - 4, "Tablet's heat", 18, INK, 500) + text(PAD, Y(48) + 20, "(skin sensor)", 16, QUIET)
    b += rect(x0, 34, end - x0, Y(48) - 34, bad[0], 8, extra='opacity=".6"')
    b += path(f"M{x0} {Y(48):g}H{end}", stroke=bad[2], sw=2, extra='stroke-dasharray="7 6"') + text(end - 10, Y(48) - 12, "Critical: 48 °C", 16, bad[1], 500, "end")
    b += path(f"M{X(0):g} {Y(48.06):g}V262M{X(35):g} {Y(45.6):g}V262", stroke="#8A9099", sw=1.5, extra='stroke-dasharray="3 6"')
    b += circle(X(0), Y(48.06), 9, bad[2]) + text(X(0) + 16, Y(48.06) + 32, "48.06 °C", 18, INK, 500)
    b += circle(X(35), Y(45.6), 9, ok[2]) + text(X(35) - 16, Y(45.6) + 6, "45.60 °C, below critical", 18, INK, 500, "end")
    y = 262
    b += text(PAD, y + 34, "Monitor", 18, INK, 500)
    for a, z, k, t in ((x0, X(0), "good", "On"), (X(0), X(35), "bad", "Stays off, although the tablet cools"), (X(35), end, "good", "On")):
        b += rect(a + 1.5, y, z - a - 3, 56, TONE[k][0], 10) + mark(a + 22, y + 28, k, 11) + text(a + 40, y + 34, t, 18, TONE[k][1], 500)
    b += text(X(0), y + 84, "0 s", 16, QUIET, anchor="middle") + text(X(35), y + 84, "35 s", 16, QUIET, anchor="middle")
    b += text(X(35), y + 110, "enable-display", 16, INK, 500, "middle", True)
    return svg(w, h, b, "The monitor turns off at 48.06 °C. 35 seconds later the tablet has cooled to 45.60 °C, but the monitor is still off until the command enable-display turns it on.")


save("hardware/displays/assets/thermal-dropout.svg", dropout())
