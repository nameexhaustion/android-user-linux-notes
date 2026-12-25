"""Distance over time of a glide: Android, Honor's MagicOS and Termux's TerminalView. Run: python3 figures/scrolling.py

Android's curve is calculated as in android.widget.Scroller, at 2.5 pixels per dp. Honor's is the formula in the
tablet's SmartSlideOverScroller. Both are compared with what the tablet's own classes returned (MEASURED, HONOR).
"""
from math import exp, log

from figlib import *

DENSITY, FRICTION, INFLEXION = 2.5, 0.015, 0.35
RATE = log(0.78) / log(0.9)
COEFF = FRICTION * 9.80665 * 39.37 * DENSITY * 160 * 0.84

MEASURED = {1250: (146, 333), 2500: (486, 555), 5000: (1618, 924), 10000: (5392, 1540)}  # Scroller: pixels, ms
HONOR = {  # flick: pixels, ms, and the position at each tenth of the time
    1250: (446, 1910, (1, 214, 325, 383, 414, 429, 438, 442, 444, 445, 446)),
    10000: (3571, 3008, (6, 1709, 2602, 3068, 3311, 3438, 3504, 3539, 3557, 3566, 3571)),
}


def solve(f, v):
    lo, hi = 0.0, 1.0
    for _ in range(50):
        mid = (lo + hi) / 2
        lo, hi = (lo, mid) if f(mid) > v else (mid, hi)
    return lo


def spline(t):
    """The share of the distance covered at a share t of the time."""
    p1, p2 = 0.5 * INFLEXION, INFLEXION
    x = solve(lambda x: 3 * x * (1 - x) * ((1 - x) * p1 + x * p2) + x ** 3, t)
    return 3 * x * (1 - x) * ((1 - x) * 0.5 + x) + x ** 3


def android(v):
    """(distance, ms, position at a time) of a flick at v units per second."""
    k = log(INFLEXION * v / COEFF)
    d, ms = COEFF * exp(RATE / (RATE - 1) * k), 1000 * exp(k / (RATE - 1))
    return d, ms, lambda t: d * spline(min(t / ms, 1))


def honor(v):
    d, ms, _ = HONOR[v]
    return d, ms, lambda t: d * min(1, 1 + exp(-6.5 * 595 / 600) - exp(-6.5 * t / ms))


for v, (px, ms) in MEASURED.items():
    d, t, _ = android(v)
    assert abs(d - px) <= 1 and abs(t - ms) <= 1, (v, d, t)
for v, (_, ms, seen) in HONOR.items():
    for i, px in enumerate(seen):
        assert abs(honor(v)[2](ms * i // 10) - px) <= 1, (v, i, px)

ANDROID, OTHER = PRIMARY, "#C4500A"


def key(x, y, colour, label, dash=False):
    return (path(f"M{x} {y}h34", stroke=colour, sw=4, extra='stroke-dasharray="9 8"' if dash else "")
            + text(x + 46, y + 6, label, 18))


def plot(w, h, xmax, xstep, ymax, ystep, curves):
    """curves: (glide, colour, dashed, label, label's offset, its anchor). A dot marks where a glide ends."""
    left, right, top, bottom = 66, 22, 20, 62
    X = lambda ms: left + ms / xmax * (w - left - right)
    Y = lambda px: h - bottom - px / ymax * (h - top - bottom)
    b = rect(0, 0, w, h, SURFACE, 16, OUTLINE)
    for v in range(0, ymax + 1, ystep):
        b += path(f"M{left} {Y(v):.1f}H{w - right}", stroke="#8A9099" if v == 0 else "#E1E5EA", sw=1.5)
        b += text(left - 10, Y(v) + 6, str(v), 16, QUIET, anchor="end")
    for ms in range(0, xmax + 1, xstep):
        b += text(X(ms), h - bottom + 24, f"{ms / 1000:g}", 16, QUIET, anchor="middle")
    b += text(left + (w - left - right) / 2, h - 12, "Seconds after the finger lifts", 16, QUIET, anchor="middle")
    for (d, ms, at_time), colour, dashed, label, (dx, dy), anchor in curves:
        points = [(X(ms * i / 120), Y(at_time(ms * i / 120))) for i in range(121)]
        b += path("M" + "L".join(f"{x:.1f} {y:.1f}" for x, y in points), stroke=colour, sw=3.5,
                  extra='stroke-dasharray="9 8"' if dashed else "")
        x, y = points[-1]
        b += circle(x, y, 6.5, colour, SURFACE, 2)
        words = "".join(text(x + dx, y + dy + i * 20, line, 16, INK, 500 if i == 0 else 400, anchor) for i, line in enumerate(label))
        b += f'<g stroke="{SURFACE}" stroke-width="6" stroke-linejoin="round" paint-order="stroke">{words}</g>'
    return b


H = 330
panels = ""
for i, (v, name, ymax, ystep, a, o) in enumerate((
        (1250, "Slow flick, 1250 pixels per second", 500, 100, ((14, 6), "start"), ((0, 28), "end")),
        (10000, "Fast flick, 10000 pixels per second", 6000, 1000, ((14, 6), "start"), ((0, 28), "end")))):
    curves = [(android(v), ANDROID, False, [f"{MEASURED[v][0]} px"], *a), (honor(v), OTHER, True, [f"{HONOR[v][0]} px"], *o)]
    x = PAD + i * (PW + GAP)
    panels += text(x + 4, 88, name, 19, INK, 500) + at(x, 104, plot(PW, H, 3200, 1000, ymax, ystep, curves))
save("devices/honor/assets/fling-curves.svg", svg(
    PAD * 2 + PW * 2 + GAP, 104 + H + PAD,
    key(PAD + 4, 42, ANDROID, "Android's curve, in use") + key(PAD + 290, 42, OTHER, "Honor's curve, switched off", True)
    + text(PAD * 2 + PW * 2 + GAP - PAD - 4, 48, "Distance in pixels", 16, QUIET, anchor="end") + panels,
    "Two charts of the distance a list glides over time. After a slow flick, Android's curve ends at 146 pixels in 0.3 seconds and "
    "Honor's at 446 in 1.9. After a fast one, Android's ends at 5392 pixels in 1.5 seconds and Honor's at 3571 in 3."))

# TerminalView: a quarter of the speed, and each unit of distance is a line, here 40 pixels high. It shows whole lines.
LINE = 40
rows, ms, at_time = android(5000 / 4)
terminal = (rows * LINE, ms, lambda t: round(at_time(t)) * LINE)
W = PW * 2 + GAP
save("android/windows-and-input/assets/terminal-fling-curves.svg", svg(
    PAD * 2 + W, 72 + 380 + PAD,
    key(PAD + 4, 42, TONE["bad"][2], "Termux's TerminalView") + key(PAD + 290, 42, ANDROID, "An Android list", True)
    + text(PAD + W - 4, 48, "Distance in pixels", 16, QUIET, anchor="end")
    + at(PAD, 72, plot(W, 380, 1000, 200, 6000, 1000, [
        (terminal, TONE["bad"][2], False, ["146 lines, about 5800 px", "Stops after 0.33 s"], (18, 6), "start"),
        (android(5000), ANDROID, True, ["1618 px, about 40 lines", "Stops after 0.92 s"], (0, -40), "end")])),
    "Distance over time after the same flick at 5000 pixels per second. Termux's TerminalView races through 146 lines, about 5800 "
    "pixels, and stops after 0.33 seconds. An Android list glides 1618 pixels and slows down over 0.92 seconds."))
